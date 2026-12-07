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
anchor. A URL missing from the manifest, an excerpt not found in the cached text, or a duplicate
claim id stops the build with every problem listed; nothing is written.

claims.yml shape::

    schema_version: 1
    topic: existing_guides_refresh
    claims:
      - id: claim_swebv_stopped            # unique; prefix claim_
        text: "OpenAI stopped reporting SWE-bench Verified scores ..."
        family: benchmarks                 # free label for grouping
        chapters: [evaluation/08-benchmark-literacy]
        evidence:
          - url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
            excerpt: "This is why we have stopped reporting SWE-bench Verified scores, ..."
            occurrence: 1                  # optional: which match, when the text repeats
            source_type: vendor            # research_toolkit enum
            source_quality: primary        # primary | official | secondary
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Any

import yaml

TOOLKIT = Path.home() / "Claude" / "research_toolkit" / "scripts" / "build_excerpt_anchor.py"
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


def load_claims(path: Path) -> dict[str, Any]:
    """Read claims.yml and check its shape; raise ValueError listing every problem.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "claims.yml"
    >>> _ = f.write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> load_claims(f)["topic"]
    't'
    """
    if not path.is_file():
        raise ValueError(f"claims file not found: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not data.get("topic"):
        raise ValueError(f"{path}: needs schema_version: 1, a topic and a claims list")
    problems: list[str] = []
    seen: set[str] = set()
    for i, claim in enumerate(data.get("claims") or []):
        loc = f"{path.name}: claims[{i}]"
        cid = claim.get("id") if isinstance(claim, dict) else None
        if not isinstance(cid, str) or not cid.startswith("claim_"):
            problems.append(f"{loc}: id must be a string starting with claim_")
            continue
        if cid in seen:
            problems.append(f"{loc}: duplicate id {cid}")
        seen.add(cid)
        if not str(claim.get("text", "")).strip():
            problems.append(f"{loc} ({cid}): text is empty")
        if not claim.get("evidence"):
            problems.append(f"{loc} ({cid}): no evidence")
        for j, ev in enumerate(claim.get("evidence") or []):
            eloc = f"{loc} ({cid}).evidence[{j}]"
            if not str(ev.get("url", "")).startswith(("https://", "http://")):
                problems.append(f"{eloc}: url must be http(s)")
            if not str(ev.get("excerpt", "")).strip():
                problems.append(f"{eloc}: excerpt is empty")
            if ev.get("source_type") not in SOURCE_TYPES:
                problems.append(f"{eloc}: source_type must be one of {sorted(SOURCE_TYPES)}")
            if ev.get("source_quality") not in SOURCE_QUALITIES:
                problems.append(f"{eloc}: source_quality must be one of {sorted(SOURCE_QUALITIES)}")
    if problems:
        raise ValueError("\n".join(problems))
    return data


def load_manifest(path: Path) -> dict[str, dict[str, Any]]:
    """Return {source_url: manifest entry}; the newest capture wins when a URL repeats.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "m.yml"
    >>> row = "{cache_id: c1, source_url: 'https://a', fetched_at: 2026-01-01}"
    >>> _ = f.write_text("entries:\\n- " + row + "\\n")
    >>> load_manifest(f)["https://a"]["cache_id"]
    'c1'
    """
    if not path.is_file():
        raise ValueError(f"cache manifest not found: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    by_url: dict[str, dict[str, Any]] = {}
    for entry in data.get("entries") or []:
        url = entry.get("source_url")
        if url and (
            url not in by_url or str(entry["fetched_at"]) >= str(by_url[url]["fetched_at"])
        ):
            by_url[url] = entry
    return by_url


def anchor(manifest: Path, cache_id: str, excerpt: str, occurrence: int | None) -> dict[str, Any]:
    """Return the excerpt_anchor for *excerpt* in a cached capture; raise ValueError if not found.

    Runs research_toolkit's build_excerpt_anchor.py, which verifies the anchor it emits.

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
        "--cache-id",
        cache_id,
        "--json",
        "--excerpt",
        excerpt,
    ]
    if occurrence:
        cmd += ["--occurrence", str(occurrence)]
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0:
        raise ValueError((run.stderr or run.stdout).strip())
    out = json.loads(run.stdout)
    return out.get("excerpt_anchor", out)


def missing_chapters(claims: list[dict[str, Any]], content_root: Path) -> list[str]:
    """List each claim's chapter ids that name no ``<content_root>/<id>.mdx`` file.

    Examples
    --------
    >>> import tempfile
    >>> root = Path(tempfile.mkdtemp())
    >>> (root / "g").mkdir()
    >>> _ = (root / "g" / "01-a.mdx").write_text("")
    >>> missing_chapters([{"id": "claim_x", "chapters": ["g/01-a", "g/02-b"]}], root)
    ['claim_x: chapter g/02-b has no file g/02-b.mdx under the content root']
    """
    problems = []
    for claim in claims:
        for chapter in claim.get("chapters") or []:
            if not (content_root / f"{chapter}.mdx").is_file():
                problems.append(
                    f"{claim['id']}: chapter {chapter} has no file {chapter}.mdx under the "
                    "content root"
                )
    return problems


def merged_manifest(paths: list[Path], out: Path) -> Path:
    """Write the entries of several cache manifests, which must share a cache_root, to *out*.

    Examples
    --------
    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "a.yml").write_text("cache_root: /c\\nentries:\\n- {cache_id: a}\\n")
    >>> _ = (d / "b.yml").write_text("cache_root: /c\\nentries:\\n- {cache_id: b}\\n")
    >>> m = yaml.safe_load(merged_manifest([d / "a.yml", d / "b.yml"], d / "m.yml").read_text())
    >>> [e["cache_id"] for e in m["entries"]], m["cache_root"]
    (['a', 'b'], '/c')
    """
    docs = []
    for path in paths:
        if not path.is_file():
            raise ValueError(f"cache manifest not found: {path}")
        docs.append(yaml.safe_load(path.read_text(encoding="utf-8")) or {})
    roots = {str(d.get("cache_root")) for d in docs}
    if len(roots) != 1:
        raise ValueError(f"manifests disagree on cache_root: {sorted(roots)}")
    merged = dict(docs[0])
    merged["entries"] = [e for d in docs for e in (d.get("entries") or [])]
    out.write_text(yaml.safe_dump(merged, sort_keys=False, allow_unicode=True), encoding="utf-8")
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
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "claims.yml").write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> _ = (d / "cache_manifest.yml").write_text("entries: []\\n")
    >>> ledger, records = build(d, "2026-12-07")
    >>> ledger["schema_version"], ledger["entries"], records
    (3, [], [])
    """
    claims_doc = load_claims(claims_path or folder / "claims.yml")
    manifest_path = manifest_path or folder / "cache_manifest.yml"
    by_url = load_manifest(manifest_path)
    topic = claims_doc["topic"]
    entries: dict[tuple[str, str, int], dict[str, Any]] = {}
    problems: list[str] = []
    if content_root is not None:
        problems += missing_chapters(claims_doc.get("claims") or [], content_root)
    records: list[dict[str, Any]] = []
    for claim in claims_doc.get("claims") or []:
        records.append(
            {
                "record_type": "claim",
                "id": claim["id"],
                "text": claim["text"].strip(),
                "topic": topic,
                "family": claim.get("family", ""),
                "chapters": claim.get("chapters", []),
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
                    "rights_status": "private_use",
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


def check_staging(args: argparse.Namespace) -> int:
    """Anchor every excerpt of a staging claims file; print a summary or every problem.

    Returns 0 when every excerpt anchors, every chapter exists (with --content-root) and no id
    repeats one in the folder's claims.yml; otherwise 2. Writes nothing.

    Examples
    --------
    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "claims.yml").write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> _ = (d / "cache_manifest.yml").write_text("cache_root: /c\\nentries: []\\n")
    >>> _ = (d / "s.yml").write_text("schema_version: 1\\ntopic: t\\nclaims: []\\n")
    >>> ns = argparse.Namespace(folder=d, check=d / "s.yml", extra_manifest=[], date="x",
    ...                         content_root=None)
    >>> check_staging(ns)
    check: 0 claims, 0 evidence entries, 0 anchored links in s.yml
    0
    """
    import tempfile

    try:
        main_ids = {c["id"] for c in load_claims(args.folder / "claims.yml").get("claims") or []}
        staged = load_claims(args.check).get("claims") or []
        clashes = sorted(main_ids & {c["id"] for c in staged})
        if clashes:
            raise ValueError(f"ids already in claims.yml: {', '.join(clashes)}")
        with tempfile.TemporaryDirectory() as tmp:
            manifest = merged_manifest(
                [args.folder / "cache_manifest.yml", *args.extra_manifest], Path(tmp) / "m.yml"
            )
            ledger, records = build(args.folder, args.date, args.content_root, args.check, manifest)
    except ValueError as exc:
        print(f"check: {exc}", file=sys.stderr)
        return 2
    links = sum(len(e["supports"]) for e in ledger["entries"])
    print(
        f"check: {len(records)} claims, {len(ledger['entries'])} evidence entries, "
        f"{links} anchored links in {args.check.name}"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    """Build and write the ledger and claim graph for a folder; print a summary or every problem.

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
        default=None,
        help="check that each claim's chapters exist as <root>/<id>.mdx (e.g. src/content)",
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
    try:
        ledger, records = build(args.folder, args.date, args.content_root)
    except ValueError as exc:
        print(f"build-ledger: {exc}", file=sys.stderr)
        return 2
    header = (
        f"# Evidence ledger — {ledger['topic']}. GENERATED by scripts/research/build_ledger.py"
        " from\n# claims.yml + cache_manifest.yml; edit claims.yml and rerun, never this file.\n\n"
    )
    (args.folder / "evidence_ledger.yml").write_text(
        header + yaml.safe_dump(ledger, sort_keys=False, allow_unicode=True, width=100),
        encoding="utf-8",
    )
    (args.folder / "claim_graph.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in records),
        encoding="utf-8",
    )
    links = sum(len(e["supports"]) for e in ledger["entries"])
    print(
        f"build-ledger: {len(records)} claims, {len(ledger['entries'])} evidence entries, "
        f"{links} anchored links -> {args.folder}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
