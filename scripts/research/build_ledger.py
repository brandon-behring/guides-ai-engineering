#!/usr/bin/env python3
"""Build a strict-live v3 evidence ledger from a hand-written claims file.

A guide's ledger folder (``docs/research/<topic>/``) holds:

- ``claims.yml`` (written by hand): each perishable claim the guides make, the chapters that make
  it, and the verbatim excerpts of cached pages that support it;
- ``cache_manifest.yml``: the cached captures (from ``research_toolkit/scripts/cache_source.py``).

This script writes, from those two files:

- ``evidence_ledger.yml`` (schema_version 3): one entry per (url, excerpt), each support link a
  ``verbatim_match`` with an ``excerpt_anchor`` (byte offsets plus sha256 of the span), computed by
  ``research_toolkit/scripts/build_excerpt_anchor.py`` and self-verified by it;
- ``claim_graph.jsonl``: one ``claim`` record per claim, whose text the citation audit uses for its
  relevance check.

``/citation-audit`` (``research_toolkit/scripts/verify_citations.py <folder>``) then re-checks every
anchor. A malformed claims file or manifest, a URL missing from the manifest, an excerpt not found
in the cached text, a chapter id with no chapter file under ``src/content``, a duplicate claim id or
a build with no evidence stops the build with every problem listed; nothing is written. Otherwise
both files are replaced together. The build warns of an excerpt the toolkit matched only by
ignoring whitespace, so that the ledger stores other text than its hash covers (``--check``
refuses one), and of two claims that cite one excerpt with different metadata. A revisit
record leads to the capture it refers to, and each entry's ``rights_status`` is its capture's.

claims.yml shape::

    schema_version: 1
    topic: existing_guides_refresh
    claims:
      - id: claim_swebv_stopped            # unique; prefix claim_
        text: "OpenAI stopped reporting SWE-bench Verified scores ..."
        family: benchmarks                 # free label for grouping
        chapters: [evaluation/08-benchmark-literacy]   # required; [] when no chapter makes it
        evidence:
          - url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
            excerpt: "This is why we have stopped reporting SWE-bench Verified scores, ..."
            occurrence: 1                  # optional: which match (>= 1), when the text repeats
            source_type: vendor            # research_toolkit enum
            source_quality: primary        # primary | official | secondary
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parents[2]
CONTENT_ROOT = REPO / "src" / "content"
TOOLKIT = Path.home() / "Claude" / "research_toolkit" / "scripts" / "build_excerpt_anchor.py"
ANCHOR_TIMEOUT = 120.0  # seconds one build_excerpt_anchor.py run may take
# research_toolkit's ALLOWED_RIGHTS_STATUS (validators/v2_common.py).
RIGHTS_STATUSES = frozenset({"public", "private_use", "restricted", "unknown", "cache_only"})
SOURCE_TYPES = frozenset(
    {
        "paper",
        "dataset",
        "repo",
        "vendor",
        "standard",
        "policy",
        "benchmark",
        "leaderboard",
        "blog",
        "api",
        "other",
    }
)
SOURCE_QUALITIES = frozenset({"primary", "official", "secondary"})
SHA256_HEX = re.compile(r"[0-9a-f]{64}")
MANIFEST_FIELDS = ("cache_id", "source_url", "text_path")
# Errors that mean the input is bad. A KeyError, TypeError or AttributeError should not reach
# main once the inputs are validated; if one does, it is still reported, never a traceback.
INPUT_ERRORS = (ValueError, OSError, yaml.YAMLError, KeyError, TypeError, AttributeError)


class NoAliasDumper(yaml.SafeDumper):
    """A SafeDumper that writes a shared object in full at each use, never as ``&id``/``*id``.

    Examples
    --------
    >>> shared = {"a": 1}
    >>> print(yaml.dump([shared, shared], Dumper=NoAliasDumper), end="")
    - a: 1
    - a: 1
    """

    def ignore_aliases(self, data: Any) -> bool:
        """Return True for every object, so no anchor or alias is written.

        Examples
        --------
        >>> NoAliasDumper(None).ignore_aliases({"a": 1})
        True
        """
        return True


def kind(value: Any) -> str:
    """Name the YAML kind of *value* for an error message.

    Examples
    --------
    >>> kind(None), kind({}), kind("x")
    ('nothing (missing or null)', 'dict', 'str')
    """
    return "nothing (missing or null)" if value is None else type(value).__name__


def read_yaml(path: Path, what: str) -> Any:
    """Return the parsed YAML of *path*; raise ValueError if it is missing or not valid YAML.

    Examples
    --------
    >>> read_yaml(Path("/nonexistent.yml"), "claims file")
    Traceback (most recent call last):
    ValueError: claims file not found: /nonexistent.yml
    """
    if not path.is_file():
        raise ValueError(f"{what} not found: {path}")
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValueError(f"{path}: not valid YAML: {exc}") from exc


def capture_time(value: Any) -> datetime:
    """Return a capture's ``fetched_at`` as an aware datetime; raise ValueError if it is not one.

    A date is midnight UTC and a time without an offset is UTC, so captures written in different
    forms compare by the moment they were made, not by their spelling.

    Examples
    --------
    >>> capture_time(date(2026, 12, 7)).isoformat()
    '2026-12-07T00:00:00+00:00'
    >>> # As strings, "T" sorts after " ", so the earlier capture would win.
    >>> capture_time("2026-12-07T08:00:00+00:00") < capture_time("2026-12-07 09:00:00+00:00")
    True
    >>> capture_time("yesterday")
    Traceback (most recent call last):
    ValueError: fetched_at 'yesterday' is not an ISO date or date-time
    """
    if isinstance(value, datetime):
        moment = value
    elif isinstance(value, date):
        moment = datetime(value.year, value.month, value.day)
    elif isinstance(value, str):
        try:
            moment = datetime.fromisoformat(value.strip())
        except ValueError as exc:
            raise ValueError(f"fetched_at {value!r} is not an ISO date or date-time") from exc
    else:
        raise ValueError(f"fetched_at must be a date or an ISO date-time, got {kind(value)}")
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def evidence_problems(ev: Any, loc: str) -> list[str]:
    """Return what is wrong with one evidence item of a claim; an empty list when nothing is.

    Examples
    --------
    >>> ok = dict(url="https://a", excerpt="x", source_type="api", source_quality="official")
    >>> evidence_problems(ok, "e")
    []
    >>> evidence_problems(dict(ok, occurrence=True), "e")
    ['e: occurrence must be an integer >= 1, got True']
    >>> evidence_problems("https://a", "e")
    ['e: must be a mapping (url, excerpt, source_type, source_quality), got str']
    """
    if not isinstance(ev, dict):
        return [
            f"{loc}: must be a mapping (url, excerpt, source_type, source_quality), got {kind(ev)}"
        ]
    problems = []
    url = ev.get("url")
    if not isinstance(url, str) or not url.startswith(("https://", "http://")):
        problems.append(f"{loc}: url must be http(s)")
    excerpt = ev.get("excerpt")
    if not isinstance(excerpt, str):
        problems.append(f"{loc}: excerpt must be a string, got {kind(excerpt)}")
    elif not excerpt.strip():
        problems.append(f"{loc}: excerpt is empty")
    occ = ev.get("occurrence")
    if occ is not None and (type(occ) is not int or occ < 1):
        problems.append(f"{loc}: occurrence must be an integer >= 1, got {occ!r}")
    if not isinstance(ev.get("source_type"), str) or ev["source_type"] not in SOURCE_TYPES:
        problems.append(f"{loc}: source_type must be one of {sorted(SOURCE_TYPES)}")
    if (
        not isinstance(ev.get("source_quality"), str)
        or ev["source_quality"] not in SOURCE_QUALITIES
    ):
        problems.append(f"{loc}: source_quality must be one of {sorted(SOURCE_QUALITIES)}")
    return problems


def claim_problems(claim: dict[str, Any], loc: str) -> list[str]:
    """Return what is wrong with a claim whose id is valid; an empty list when nothing is.

    ``chapters`` is required: ``[]`` says no chapter makes the claim, while a missing key is
    more likely a typo.

    Examples
    --------
    >>> ev = dict(url="https://a", excerpt="x", source_type="api", source_quality="official")
    >>> claim_problems({"id": "claim_a", "text": "t", "chapters": [], "evidence": [ev]}, "c")
    []
    >>> claim_problems({"id": "claim_a", "text": "t", "chapters": "g/01", "evidence": [ev]}, "c")
    ['c: chapters must be a list of chapter ids (write [] for none), got str']
    """
    problems = []
    text = claim.get("text")
    if not isinstance(text, str):
        problems.append(f"{loc}: text must be a string, got {kind(text)}")
    elif not text.strip():
        problems.append(f"{loc}: text is empty")
    if not isinstance(claim.get("family", ""), str):
        problems.append(f"{loc}: family must be a string")
    chapters = claim.get("chapters")
    if not isinstance(chapters, list) or not all(isinstance(c, str) and c for c in chapters):
        problems.append(
            f"{loc}: chapters must be a list of chapter ids (write [] for none), got "
            f"{kind(chapters) if not isinstance(chapters, list) else chapters}"
        )
    evidence = claim.get("evidence")
    if not evidence:
        problems.append(f"{loc}: no evidence")
    elif not isinstance(evidence, list):
        problems.append(f"{loc}: evidence must be a list, got {kind(evidence)}")
    else:
        for j, ev in enumerate(evidence):
            problems += evidence_problems(ev, f"{loc}.evidence[{j}]")
    return problems


def load_claims(path: Path) -> dict[str, Any]:
    """Read claims.yml and check its shape; raise ValueError listing every problem.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> f = Path(tmp.name) / "claims.yml"
    >>> _ = f.write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> load_claims(f)["topic"]
    't'
    >>> _ = f.write_text("schema_version: 1\\ntopic: t\\nclaim: []\\n")
    >>> load_claims(f)  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: ...claims.yml: claims must be a list, got nothing (missing or null)
    >>> tmp.cleanup()
    """
    data = read_yaml(path, "claims file")
    if not isinstance(data, dict):
        raise ValueError(f"{path}: needs schema_version: 1, a topic and a claims list")
    head = []
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        head.append("schema_version must be 1")
    if not isinstance(data.get("topic"), str) or not data["topic"].strip():
        head.append("topic must be a non-empty string")
    if not isinstance(data.get("claims"), list):
        head.append(f"claims must be a list, got {kind(data.get('claims'))}")
    if head:
        raise ValueError(f"{path}: {'; '.join(head)}")
    problems: list[str] = []
    seen: set[str] = set()
    for i, claim in enumerate(data["claims"]):
        loc = f"{path.name}: claims[{i}]"
        if not isinstance(claim, dict):
            problems.append(f"{loc}: must be a mapping (id, text, chapters, evidence)")
            continue
        cid = claim.get("id")
        if not isinstance(cid, str) or not cid.startswith("claim_"):
            problems.append(f"{loc}: id must be a string starting with claim_")
            continue
        if cid in seen:
            problems.append(f"{loc}: duplicate id {cid}")
        seen.add(cid)
        problems += claim_problems(claim, f"{loc} ({cid})")
    if problems:
        raise ValueError("\n".join(problems))
    return data


def read_manifest(path: Path, fields: tuple[str, ...] = MANIFEST_FIELDS) -> dict[str, Any]:
    """Return a cache manifest after checking every entry; raise ValueError listing problems.

    A capture needs a non-empty string for each of *fields*; a revisit record
    (``record_type: revisit``, which research_toolkit writes when a page is unchanged) needs
    ``cache_id``, ``source_url`` and a ``refers_to_cache_id`` naming a capture in the same
    manifest. Every entry needs a ``fetched_at`` that :func:`capture_time` reads, and a
    ``rights_status``, when given, from the toolkit's list. One ``cache_id`` given to two
    different ``text_path`` values is refused: the toolkit would read whichever comes last.
    ``entries`` may be absent (no captures); ``cache_root``, when present, must be a string,
    since the toolkit ignores any other value.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> f = Path(tmp.name) / "m.yml"
    >>> _ = f.write_text("entries:\\n- {cache_id: c1, source_url: 'https://a', text_path: t}\\n")
    >>> read_manifest(f)  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: ...m.yml: entries[0] (c1): fetched_at must be a date or an ISO date-time, got ...
    >>> tmp.cleanup()
    """
    doc = read_yaml(path, "cache manifest")
    doc = {} if doc is None else doc
    if not isinstance(doc, dict):
        raise ValueError(f"{path}: must be a mapping with an entries list, got {kind(doc)}")
    entries = doc.get("entries") or []
    if not isinstance(entries, list):
        raise ValueError(f"{path}: entries must be a list, got {kind(entries)}")
    problems = []
    if "cache_root" in doc and not isinstance(doc["cache_root"], str):
        problems.append(f"{path}: cache_root must be a string, got {kind(doc['cache_root'])}")
    for i, entry in enumerate(entries):
        if isinstance(entry, dict):
            problems += entry_problems(entry, f"{path}: entries[{i}]", fields)
        else:
            problems.append(f"{path}: entries[{i}] must be a mapping, got {kind(entry)}")
    if not problems:
        captures = {e.get("cache_id") for e in entries if not is_revisit(e)}
        for i, entry in enumerate(entries):
            if is_revisit(entry) and entry["refers_to_cache_id"] not in captures:
                problems.append(
                    f"{path}: entries[{i}] ({entry['cache_id']}): refers_to_cache_id "
                    f"{entry['refers_to_cache_id']} names no capture in this manifest"
                )
        problems += cache_id_conflicts(
            [(f"{path}: entries[{i}]", e) for i, e in enumerate(entries)]
        )
    if problems:
        raise ValueError("\n".join(problems))
    return {**doc, "entries": entries}


def is_revisit(entry: dict[str, Any]) -> bool:
    """Return True for a revisit record, which points to a capture instead of holding text.

    Examples
    --------
    >>> is_revisit({"record_type": "revisit"}), is_revisit({"record_type": "capture"})
    (True, False)
    """
    return entry.get("record_type") == "revisit"


def entry_problems(entry: dict[str, Any], loc: str, fields: tuple[str, ...]) -> list[str]:
    """Return what is wrong with one manifest entry; an empty list when nothing is.

    Examples
    --------
    >>> row = {"cache_id": "c", "source_url": "https://a", "fetched_at": "2026-12-07"}
    >>> entry_problems(dict(row, text_path="t"), "e", MANIFEST_FIELDS)
    []
    >>> entry_problems(dict(row, record_type="revisit"), "e", MANIFEST_FIELDS)
    ['e (c): refers_to_cache_id must be a non-empty string']
    """
    loc = f"{loc} ({entry.get('cache_id', 'no cache_id')})"
    if is_revisit(entry):
        fields = ("cache_id", "source_url", "refers_to_cache_id")
    problems = [
        f"{loc}: {field} must be a non-empty string"
        for field in fields
        if not isinstance(entry.get(field), str) or not entry[field]
    ]
    try:
        capture_time(entry.get("fetched_at"))
    except ValueError as exc:
        problems.append(f"{loc}: {exc}")
    rights = entry.get("rights_status", "private_use")
    if not isinstance(rights, str) or rights not in RIGHTS_STATUSES:
        problems.append(f"{loc}: rights_status must be one of {sorted(RIGHTS_STATUSES)}")
    return problems


def cache_id_conflicts(rows: list[tuple[str, dict[str, Any]]]) -> list[str]:
    """Name each cache_id that two captures give to different text files.

    *rows* pairs each capture with where it was read. The same cache_id for the same text file
    is allowed: research_toolkit gives one body fetched from two URLs one id.

    Examples
    --------
    >>> rows = [("a.yml", {"cache_id": "c", "text_path": "x"}),
    ...         ("b.yml", {"cache_id": "c", "text_path": "y"})]
    >>> cache_id_conflicts(rows)
    ["cache_id c names text_path 'x' in a.yml but 'y' in b.yml"]
    """
    first: dict[str, tuple[str, Any]] = {}
    problems = []
    for where, entry in rows:
        if is_revisit(entry) or "cache_id" not in entry:
            continue
        cid, text = entry["cache_id"], entry.get("text_path")
        if cid not in first:
            first[cid] = (where, text)
        elif first[cid][1] != text:
            problems.append(
                f"cache_id {cid} names text_path {first[cid][1]!r} in {first[cid][0]} "
                f"but {text!r} in {where}"
            )
    return problems


def newest_captures(entries: list[dict[str, Any]]) -> dict[str, tuple[datetime, dict[str, Any]]]:
    """Return {source_url: (time of its newest record, the capture holding its text)}.

    Records are ordered by :func:`capture_time`; of two made at the same moment, the later
    entry wins. A newest record that is a revisit resolves to the capture it refers to.
    *entries* must have passed :func:`read_manifest`.

    Examples
    --------
    >>> rows = [{"cache_id": "c1", "source_url": "https://a", "fetched_at": "2026-12-01"},
    ...         {"cache_id": "r1", "source_url": "https://a", "fetched_at": "2026-12-07",
    ...          "record_type": "revisit", "refers_to_cache_id": "c1"}]
    >>> when, capture = newest_captures(rows)["https://a"]
    >>> when.date().isoformat(), capture["cache_id"]
    ('2026-12-07', 'c1')
    """
    captures = {e["cache_id"]: e for e in entries if not is_revisit(e) and "cache_id" in e}
    newest: dict[str, tuple[datetime, dict[str, Any]]] = {}
    for entry in entries:
        when = capture_time(entry["fetched_at"])
        if entry["source_url"] not in newest or when >= newest[entry["source_url"]][0]:
            newest[entry["source_url"]] = (when, entry)
    return {
        url: (when, captures[e["refers_to_cache_id"]] if is_revisit(e) else e)
        for url, (when, e) in newest.items()
    }


def load_manifest(path: Path) -> dict[str, dict[str, Any]]:
    """Return {source_url: the capture holding its newest text} for a cache manifest.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> f = Path(tmp.name) / "m.yml"
    >>> row = "{cache_id: c%s, source_url: 'https://a', fetched_at: '%s', text_path: t%s}"
    >>> rows = [row % (1, "2026-12-07 09:00:00", 1), row % (2, "2026-12-07T08:00:00", 2)]
    >>> _ = f.write_text("entries:\\n- " + "\\n- ".join(rows) + "\\n")
    >>> load_manifest(f)["https://a"]["cache_id"]
    'c1'
    >>> tmp.cleanup()
    """
    newest = newest_captures(read_manifest(path)["entries"])
    return {url: capture for url, (_, capture) in newest.items()}


def cache_path(text_path: str, manifest: Path, cache_root: str | None) -> Path:
    """Return the file a manifest's ``text_path`` names, as research_toolkit resolves it.

    Mirrors ``validators.v2_common.resolve_cache_path``: an absolute or ``~`` path stands; a
    relative one is tried under ``cache_root`` (itself relative to the manifest's folder), then
    under the manifest's folder; without ``cache_root`` it is under the manifest's folder.

    Examples
    --------
    >>> cache_path("t/a.txt", Path("/d/m.yml"), "/c").as_posix()
    '/c/t/a.txt'
    >>> cache_path("t/a.txt", Path("/d/m.yml"), None).as_posix()
    '/d/t/a.txt'
    """
    p = Path(text_path).expanduser()
    if p.is_absolute():
        return p
    base = manifest.resolve().parent
    if not cache_root:
        return (base / p).resolve()
    root = Path(cache_root).expanduser()
    primary = ((root if root.is_absolute() else base / root) / p).resolve()
    local = (base / p).resolve()
    return local if not primary.exists() and local.exists() else primary


def checked_anchor(out: Any, cache_id: str) -> dict[str, Any]:
    """Return the anchor ``build_excerpt_anchor.py --json`` printed, after checking its shape.

    The toolkit prints the anchor itself: ``cache_id``, ``text_path_offset`` ``[start, end]``
    (byte offsets, ``0 <= start < end``) and ``sha256_of_span`` (64 lowercase hex digits).
    Anything else raises ValueError, so a change in the toolkit's output cannot reach the ledger.

    Examples
    --------
    >>> good = {"cache_id": "c", "text_path_offset": [3, 9], "sha256_of_span": "ab" * 32}
    >>> checked_anchor(good, "c") == good
    True
    >>> checked_anchor({"excerpt_anchor": good}, "c")  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: build_excerpt_anchor printed no valid anchor (cache_id None is not 'c'; ...
    """
    if not isinstance(out, dict):
        raise ValueError(f"build_excerpt_anchor printed no valid anchor (not a mapping): {out!r}")
    problems = []
    if out.get("cache_id") != cache_id:
        problems.append(f"cache_id {out.get('cache_id')!r} is not {cache_id!r}")
    span = out.get("text_path_offset")
    if not (
        isinstance(span, list)
        and len(span) == 2
        and all(type(x) is int for x in span)
        and 0 <= span[0] < span[1]
    ):
        problems.append(f"text_path_offset {span!r} is not [start, end] with 0 <= start < end")
    sha = out.get("sha256_of_span")
    if not isinstance(sha, str) or not SHA256_HEX.fullmatch(sha):
        problems.append(f"sha256_of_span {sha!r} is not 64 lowercase hex digits")
    if problems:
        raise ValueError(f"build_excerpt_anchor printed no valid anchor ({'; '.join(problems)})")
    return {"cache_id": cache_id, "text_path_offset": [span[0], span[1]], "sha256_of_span": sha}


def loose_excerpts(ledger: dict[str, Any]) -> list[str]:
    """Name each ledger entry whose excerpt is not, byte for byte, the span its anchor hashes.

    build_excerpt_anchor.py falls back to a match that ignores whitespace, so an excerpt typed
    with a space where the page has a line break still anchors, and the citation audit accepts
    it; but the ledger then stores text the hash does not cover.

    Examples
    --------
    >>> import hashlib
    >>> sha = hashlib.sha256(b"a\\nb").hexdigest()
    >>> anchor = {"text_path_offset": [0, 3], "sha256_of_span": sha}
    >>> entry = {"evidence_id": "ev_1", "excerpt": "a b",
    ...          "supports": [{"claim_id": "claim_x", "excerpt_anchor": anchor}]}
    >>> loose_excerpts({"entries": [entry]})  # doctest: +NORMALIZE_WHITESPACE
    ['ev_1 (claim_x): the excerpt is not the bytes its anchor [0, 3] hashes (they differ in
      whitespace); paste the span byte-exact, as find_excerpt.py prints it']
    >>> loose_excerpts({"entries": [dict(entry, excerpt="a\\nb")]})
    []
    """
    found = []
    for entry in ledger["entries"]:
        anchor = entry["supports"][0]["excerpt_anchor"]
        if hashlib.sha256(entry["excerpt"].encode("utf-8")).hexdigest() != anchor["sha256_of_span"]:
            claims = ", ".join(s["claim_id"] for s in entry["supports"])
            found.append(
                f"{entry['evidence_id']} ({claims}): the excerpt is not the bytes its anchor "
                f"{anchor['text_path_offset']} hashes (they differ in whitespace); paste the span "
                "byte-exact, as find_excerpt.py prints it"
            )
    return found


def anchor(manifest: Path, cache_id: str, excerpt: str, occurrence: int | None) -> dict[str, Any]:
    """Return the excerpt_anchor for *excerpt* in a cached capture; raise ValueError if not found.

    Runs research_toolkit's build_excerpt_anchor.py, which verifies the anchor it emits, for at
    most ``ANCHOR_TIMEOUT`` seconds. Each value goes as one ``--name=value`` token, so an
    excerpt that starts with ``-`` is not read as an option.

    Examples
    --------
    >>> anchor(Path("/nonexistent.yml"), "c", "x", None)  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    if not TOOLKIT.is_file():
        raise ValueError(f"research_toolkit not found at {TOOLKIT}")
    cmd = [
        sys.executable,
        str(TOOLKIT),
        str(manifest),
        f"--cache-id={cache_id}",
        "--json",
        f"--excerpt={excerpt}",
    ]
    if occurrence is not None:
        cmd.append(f"--occurrence={occurrence}")
    try:
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=ANCHOR_TIMEOUT)
    except subprocess.TimeoutExpired as exc:
        raise ValueError(f"build_excerpt_anchor timed out after {exc.timeout:g} s") from exc
    if run.returncode != 0:
        message = (run.stderr or run.stdout).strip()
        raise ValueError(message or f"build_excerpt_anchor exited {run.returncode}, no message")
    try:
        out = json.loads(run.stdout)
    except json.JSONDecodeError as exc:
        raise ValueError(f"build_excerpt_anchor printed no JSON ({exc}): {run.stdout!r}") from exc
    return checked_anchor(out, cache_id)


def missing_chapters(claims: list[dict[str, Any]], content_root: Path) -> list[str]:
    """List each claim's chapter ids that name no chapter file under *content_root*.

    A chapter id is ``<guide>/<file stem>`` of a ``.mdx`` or ``.md`` file. An absolute id, or
    one with an empty, ``.`` or ``..`` part, is refused even when it names a file, because it
    can reach outside the content root.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> root = Path(tmp.name)
    >>> (root / "g").mkdir()
    >>> _ = (root / "g" / "01-a.mdx").write_text("")
    >>> missing_chapters([{"id": "claim_x", "chapters": ["g/01-a", "g/02-b", "g/../g/01-a"]}], root)
    ... # doctest: +NORMALIZE_WHITESPACE
    ['claim_x: chapter g/02-b has no file g/02-b.mdx or g/02-b.md under the content root',
     'claim_x: chapter g/../g/01-a is not <guide>/<file stem> under the content root']
    >>> tmp.cleanup()
    """
    problems = []
    for claim in claims:
        for chapter in claim.get("chapters") or []:
            parts = chapter.split("/")
            if any(part in ("", ".", "..") for part in parts):
                problems.append(
                    f"{claim['id']}: chapter {chapter} is not <guide>/<file stem> under the "
                    "content root"
                )
            elif not any(
                (content_root.joinpath(*parts[:-1]) / f"{parts[-1]}{ext}").is_file()
                for ext in (".mdx", ".md")
            ):
                problems.append(
                    f"{claim['id']}: chapter {chapter} has no file {chapter}.mdx or {chapter}.md "
                    "under the content root"
                )
    return problems


def evidence_warnings(claims: list[dict[str, Any]]) -> list[str]:
    """Name each excerpt whose claims disagree in a way the ledger cannot show.

    The ledger has one entry per (url, excerpt, occurrence) and keeps the first claim's
    ``source_type`` and ``source_quality``; a later claim that declares others is overruled. An
    excerpt given once with ``occurrence: 1`` and once without it becomes two identical entries.

    Examples
    --------
    >>> ev = dict(url="https://a", excerpt="x", source_type="api", source_quality="official")
    >>> claims = [{"id": "claim_a", "evidence": [ev]},
    ...           {"id": "claim_b", "evidence": [dict(ev, source_type="blog")]},
    ...           {"id": "claim_c", "evidence": [dict(ev, occurrence=1)]}]
    >>> for w in evidence_warnings(claims):  # doctest: +NORMALIZE_WHITESPACE
    ...     print(w)
    claim_b: https://a: excerpt 'x' is declared blog/official here but api/official by claim_a;
      the ledger keeps api/official
    claim_c: https://a: excerpt 'x' is given both with occurrence: 1 and without it, so the
      ledger holds it twice
    """
    first: dict[tuple[str, str, int], tuple[str, str]] = {}
    occurrences: dict[tuple[str, str], set[int]] = {}
    warnings = []
    for claim in claims:
        for ev in claim["evidence"]:
            key = (ev["url"], ev["excerpt"], ev.get("occurrence") or 0)
            where = f"{claim['id']}: {ev['url']}: excerpt {shorten(ev['excerpt'])!r}"
            meta = f"{ev['source_type']}/{ev['source_quality']}"
            if key not in first:
                first[key] = (claim["id"], meta)
            elif first[key][1] != meta:
                warnings.append(
                    f"{where} is declared {meta} here but {first[key][1]} by {first[key][0]}; "
                    f"the ledger keeps {first[key][1]}"
                )
            # 0 stands for "no occurrence given"; it and 1 name the same span when both anchor.
            seen = occurrences.setdefault(key[:2], set())
            if key[2] in (0, 1) and key[2] not in seen and 1 - key[2] in seen:
                warnings.append(
                    f"{where} is given both with occurrence: 1 and without it, so the ledger "
                    "holds it twice"
                )
            seen.add(key[2])
    return warnings


def shorten(text: str, limit: int = 60) -> str:
    """Return *text*, cut to *limit* characters with an ellipsis when it is longer.

    Examples
    --------
    >>> shorten("abcdef", 5)
    'ab...'
    """
    return text if len(text) <= limit else text[: limit - 3] + "..."


def merged_manifest(paths: list[Path], out: Path) -> Path:
    """Write the captures of several cache manifests to *out*, each with its text path resolved.

    Each ``text_path`` becomes the absolute path :func:`cache_path` resolves against its own
    manifest, so the merged file, written elsewhere, reads the same files; the manifests need
    not share a ``cache_root``. A cache_id given to two different files is refused.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> d = Path(tmp.name)
    >>> row = "{cache_id: %s, source_url: 'https://%s', fetched_at: 2026-12-07, text_path: t}"
    >>> _ = (d / "a.yml").write_text("cache_root: /c\\nentries:\\n- " + row % ("a", "a") + "\\n")
    >>> _ = (d / "b.yml").write_text("entries:\\n- " + row % ("b", "b") + "\\n")
    >>> m = yaml.safe_load(merged_manifest([d / "a.yml", d / "b.yml"], d / "m.yml").read_text())
    >>> [(e["cache_id"], e["text_path"] == str(p)) for e, p in
    ...  zip(m["entries"], [Path("/c/t"), (d / "t").resolve()])]
    [('a', True), ('b', True)]
    >>> tmp.cleanup()
    """
    entries: list[dict[str, Any]] = []
    origins: list[tuple[str, dict[str, Any]]] = []
    for path in paths:
        doc = read_manifest(path)
        for entry in doc["entries"]:
            if not is_revisit(entry):
                text = cache_path(entry["text_path"], path, doc.get("cache_root"))
                entry = {**entry, "text_path": str(text)}
            entries.append(entry)
            origins.append((str(path), entry))
    problems = cache_id_conflicts(origins)
    if problems:
        raise ValueError("\n".join(problems))
    out.write_text(
        yaml.dump({"entries": entries}, Dumper=NoAliasDumper, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    return out


def build(
    folder: Path,
    today: str,
    content_root: Path | None = None,
    claims_path: Path | None = None,
    manifest_path: Path | None = None,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Return (evidence ledger, claim records) for *folder*; raise ValueError listing all problems.

    With *content_root*, every chapter id a claim names must be a chapter file under it.
    *claims_path* and *manifest_path* default to the folder's claims.yml and cache_manifest.yml.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> d = Path(tmp.name)
    >>> _ = (d / "claims.yml").write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> _ = (d / "cache_manifest.yml").write_text("entries: []\\n")
    >>> ledger, records = build(d, "2026-12-07")
    >>> ledger["schema_version"], ledger["entries"], records
    (3, [], [])
    >>> tmp.cleanup()
    """
    claims_doc = load_claims(claims_path or folder / "claims.yml")
    manifest_path = manifest_path or folder / "cache_manifest.yml"
    by_url = load_manifest(manifest_path)
    topic = claims_doc["topic"]
    entries: dict[tuple[str, str, int], dict[str, Any]] = {}
    problems: list[str] = []
    if content_root is not None:
        problems += missing_chapters(claims_doc["claims"], content_root)
    records: list[dict[str, Any]] = []
    for claim in claims_doc["claims"]:
        records.append(
            {
                "record_type": "claim",
                "id": claim["id"],
                "text": claim["text"].strip(),
                "topic": topic,
                "family": claim.get("family", ""),
                "chapters": claim["chapters"],
            }
        )
        for ev in claim["evidence"]:
            cached = by_url.get(ev["url"])
            if cached is None:
                problems.append(
                    f"{claim['id']}: {ev['url']} is not in cache_manifest.yml (cache it)"
                )
                continue
            key = (ev["url"], ev["excerpt"], int(ev.get("occurrence") or 0))
            if key not in entries:
                try:
                    anc = anchor(
                        manifest_path, cached["cache_id"], ev["excerpt"], ev.get("occurrence")
                    )
                except ValueError as exc:
                    problems.append(f"{claim['id']}: {ev['url']}: {exc}")
                    continue
                entries[key] = {
                    "source_url": ev["url"],
                    "source_type": ev["source_type"],
                    "source_quality": ev["source_quality"],
                    "retrieved_at": str(cached["fetched_at"]),
                    "verification_method": "cached_body",
                    "cache_ids": [cached["cache_id"]],
                    "supports": [],
                    "excerpt": ev["excerpt"],
                    "rights_status": cached.get("rights_status", "private_use"),
                    "_anchor": anc,
                }
            entries[key]["supports"].append(
                {
                    "claim_id": claim["id"],
                    "field_path": f"claims[{claim['id']}].text",
                    "evidence_role": "supports",
                    "evidence_role_strength": "full",
                    "extraction_method": "verbatim_match",
                    "link_confidence": 0.95,
                    "excerpt_anchor": entries[key]["_anchor"],
                }
            )
    if problems:
        raise ValueError("\n".join(problems))
    ledger_entries = []
    for n, entry in enumerate(entries.values(), start=1):
        entry.pop("_anchor")
        ledger_entries.append({"evidence_id": f"ev_{topic}_{n:04d}", **entry})
    ledger = {
        "schema_version": 3,
        "topic": topic,
        "generated_at": today,
        "current_as_of": today,
        "freshness_policy": "strict_live",
        "entries": ledger_entries,
    }
    return ledger, records


def ledger_yaml(ledger: dict[str, Any]) -> str:
    """Return the text of evidence_ledger.yml: a header, then the ledger with no YAML aliases.

    Supports of one entry share one anchor object; each is written out in full, so a reader that
    does not resolve aliases still sees every anchor.

    Examples
    --------
    >>> shared = {"cache_id": "c"}
    >>> text = ledger_yaml({"topic": "t", "entries": [{"a": shared}, {"b": shared}]})
    >>> "&id" in text or "*id" in text, text.count("cache_id: c")
    (False, 2)
    """
    header = (
        f"# Evidence ledger — {ledger['topic']}. GENERATED by scripts/research/build_ledger.py"
        " from\n# claims.yml + cache_manifest.yml; edit claims.yml and rerun, never this file.\n\n"
    )
    return header + yaml.dump(
        ledger, Dumper=NoAliasDumper, sort_keys=False, allow_unicode=True, width=100
    )


def report_error(prefix: str, exc: BaseException) -> int:
    """Print an input error under *prefix* (naming its type unless it is a ValueError); return 2.

    Examples
    --------
    >>> import contextlib, io
    >>> err = io.StringIO()
    >>> with contextlib.redirect_stderr(err):
    ...     report_error("build-ledger", KeyError("fetched_at"))
    2
    >>> err.getvalue()
    "build-ledger: KeyError: 'fetched_at'\\n"
    """
    name = "" if type(exc) is ValueError else f"{type(exc).__name__}: "
    print(f"{prefix}: {name}{exc}", file=sys.stderr)
    return 2


def graph_jsonl(records: list[dict[str, Any]]) -> str:
    """Return the text of claim_graph.jsonl: one JSON object per line, keys sorted.

    Examples
    --------
    >>> graph_jsonl([{"id": "claim_a", "chapters": []}])
    '{"chapters": [], "id": "claim_a"}\\n'
    """
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in records)


def write_together(files: dict[Path, str]) -> None:
    """Replace every file in *files* with its text, or leave every one as it was.

    Each text goes to a hidden sibling first, so a failed write reaches no destination; the
    siblings then replace the destinations, and if one replacement fails, those already made
    are rolled back. The error is raised again either way.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> a, b = Path(tmp.name) / "a.txt", Path(tmp.name) / "b"
    >>> _ = a.write_text("old")
    >>> b.mkdir()  # a folder, so the second replacement fails
    >>> write_together({a: "new", b: "x"})  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    IsADirectoryError: ...
    >>> a.read_text(), sorted(p.name for p in Path(tmp.name).iterdir())
    ('old', ['a.txt', 'b'])
    >>> tmp.cleanup()
    """
    staged: list[tuple[Path, Path]] = []
    replaced: list[tuple[Path, bytes | None]] = []
    try:
        for path, text in files.items():
            sibling = path.with_name(f".{path.name}.new")
            sibling.write_text(text, encoding="utf-8")
            staged.append((sibling, path))
        for sibling, path in staged:
            old = path.read_bytes() if path.is_file() else None
            os.replace(sibling, path)
            replaced.append((path, old))
    except OSError:
        for path, old in reversed(replaced):
            if old is None:
                path.unlink(missing_ok=True)
            else:
                path.write_bytes(old)
        raise
    finally:
        for sibling, _ in staged:
            sibling.unlink(missing_ok=True)


def check_staging(args: argparse.Namespace) -> int:
    """Anchor every excerpt of a staging claims file; print a summary or every problem.

    Returns 0 when every excerpt anchors byte for byte, every chapter exists (with
    --content-root), the topic is claims.yml's and no id repeats one in claims.yml; otherwise 2,
    listing every problem. Writes nothing. (A full build only warns of an excerpt that anchors
    with different whitespace, as claims.yml already holds such excerpts; new ones are refused.)

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> d = Path(tmp.name)
    >>> _ = (d / "claims.yml").write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> _ = (d / "cache_manifest.yml").write_text("cache_root: /c\\nentries: []\\n")
    >>> _ = (d / "s.yml").write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> ns = argparse.Namespace(folder=d, check=d / "s.yml", extra_manifest=[], date="x",
    ...                         content_root=None)
    >>> check_staging(ns)
    check: 0 claims, 0 evidence entries, 0 anchored links in s.yml
    0
    >>> tmp.cleanup()
    """
    import tempfile

    try:
        main_doc = load_claims(args.folder / "claims.yml")
        staged = load_claims(args.check)
        problems = []
        if staged["topic"] != main_doc["topic"]:
            problems.append(
                f"{args.check.name}: topic {staged['topic']!r} is not claims.yml's "
                f"{main_doc['topic']!r}"
            )
        clashes = sorted(
            {c["id"] for c in main_doc["claims"]} & {c["id"] for c in staged["claims"]}
        )
        if clashes:
            problems.append(f"ids already in claims.yml: {', '.join(clashes)}")
        with tempfile.TemporaryDirectory() as tmp:
            manifest = merged_manifest(
                [args.folder / "cache_manifest.yml", *args.extra_manifest], Path(tmp) / "m.yml"
            )
            try:
                ledger, records = build(
                    args.folder, args.date, args.content_root, args.check, manifest
                )
                problems += loose_excerpts(ledger)
            except ValueError as exc:
                problems.append(str(exc))
        if problems:
            raise ValueError("\n".join(problems))
    except INPUT_ERRORS as exc:
        return report_error("check", exc)
    for warning in evidence_warnings(staged["claims"]):
        print(f"check: warning: {warning}", file=sys.stderr)
    links = sum(len(e["supports"]) for e in ledger["entries"])
    print(
        f"check: {len(records)} claims, {len(ledger['entries'])} evidence entries, "
        f"{links} anchored links in {args.check.name}"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    """Build and write the ledger and claim graph for a folder; print a summary or every problem.

    Both files are serialized before either is written, and are replaced together. A build that
    yields no evidence writes nothing: research_toolkit's ledger validator rejects an empty
    ledger.

    Examples
    --------
    >>> main(["/nonexistent-folder"])  # doctest: +ELLIPSIS
    2
    """
    parser = argparse.ArgumentParser(description="Build evidence_ledger.yml from claims.yml.")
    parser.add_argument("folder", type=Path, help="ledger folder, e.g. docs/research/<topic>")
    parser.add_argument("--date", default=date.today().isoformat(), help="generated_at date")
    parser.add_argument(
        "--content-root",
        type=Path,
        default=CONTENT_ROOT,
        help="each claim's chapters must exist as <root>/<id>.mdx or .md (default: this "
        "repository's src/content)",
    )
    parser.add_argument(
        "--check",
        type=Path,
        default=None,
        metavar="CLAIMS",
        help="check a staging claims file instead (anchors only; writes nothing). Its ids must "
        "not repeat claims.yml's",
    )
    parser.add_argument(
        "--extra-manifest",
        type=Path,
        action="append",
        default=[],
        help="with --check: a staging cache manifest to search besides cache_manifest.yml",
    )
    args = parser.parse_args(argv)
    if args.check is not None:
        return check_staging(args)
    if args.extra_manifest:
        parser.error("--extra-manifest works only with --check; a build reads cache_manifest.yml")
    try:
        ledger, records = build(args.folder, args.date, args.content_root)
        if not ledger["entries"]:
            raise ValueError(
                f"{args.folder / 'claims.yml'} yields no evidence, and research_toolkit rejects "
                "an empty ledger; nothing written"
            )
        warnings = evidence_warnings(load_claims(args.folder / "claims.yml")["claims"])
        warnings += loose_excerpts(ledger)
        write_together(
            {
                args.folder / "evidence_ledger.yml": ledger_yaml(ledger),
                args.folder / "claim_graph.jsonl": graph_jsonl(records),
            }
        )
    except INPUT_ERRORS as exc:
        return report_error("build-ledger", exc)
    for warning in warnings:
        print(f"build-ledger: warning: {warning}", file=sys.stderr)
    links = sum(len(e["supports"]) for e in ledger["entries"])
    print(
        f"build-ledger: {len(records)} claims, {len(ledger['entries'])} evidence entries, "
        f"{links} anchored links -> {args.folder}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
