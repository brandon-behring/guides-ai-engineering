#!/usr/bin/env python3
"""Fail when a chapter or demo names a company, product, model or law outside a ``<DatedCallout>``.

Rule 3 of CLAUDE.md: durable prose names no company, model, product version or price; those
appear only inside a ``<DatedCallout>``, which prints its date and source. This lint enforces the
names listed in ``scripts/freshness/dated_names.tsv``.

What is scanned:

- every ``.md``/``.mdx`` chapter under ``src/content/<guide>/`` (not ``src/content/frontmatter/``);
- every demo file ``src/data/*_demo.json``.

What is not a hit:

- text inside a ``<DatedCallout ...>...</DatedCallout>`` block, its opening tag included;
- the frontmatter keys ``sources`` and ``provenance`` (a source label names its publisher, and
  ``ai_tools`` names the authoring model); other keys, such as ``title``, ``description`` and the
  learning objectives, are rendered and are scanned;
- ``import`` lines, and URLs (``https://...``), which name a domain rather than state a fact;
- a line carrying ``names-ok: <reason>`` in an MDX comment, for a durable use such as a paper title
  (``{/* names-ok: paper title */}``). The reason is required.

``--baseline FILE`` holds ``path<TAB>id<TAB>count`` rows: tolerated hits. A file fails when it has
more hits for a name than its row allows, and a row fails as stale when the file now has fewer, so a
baseline can only shrink. ``--shrink-baseline`` rewrites the file with the lower counts and never
raises one. The repository needs none since Wave 1 (2026-12-07); the option stays for bringing in a
corpus written before the lint.

Exit codes: 0 clean; 1 a hit beyond the baseline, or a stale baseline row; 2 the name list, the
baseline or a scanned folder is missing or malformed.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
NAMES = REPO / "scripts" / "freshness" / "dated_names.tsv"
COLUMNS = ("id", "pattern", "kind", "note")
KINDS = frozenset({"company", "model", "product", "law"})
SKIPPED_FRONTMATTER_KEYS = frozenset({"sources", "provenance"})
NON_CHAPTER_DIRS = frozenset({"frontmatter"})
OPEN_TAG = re.compile(r"<DatedCallout\b")
CLOSE_TAG = re.compile(r"</DatedCallout\s*>")
URL = re.compile(r"https?://[^\s\"'<>)\]]+")
ALLOW = re.compile(r"names-ok:\s*\w")  # a reason is required: "names-ok: */" does not count
TOP_KEY = re.compile(r"^([A-Za-z_][\w-]*)\s*:")


@dataclass(frozen=True)
class Name:
    """One listed name: its id, compiled case-sensitive pattern, kind and note."""

    id: str
    pattern: re.Pattern[str]
    kind: str
    note: str


def parse_names(text: str, origin: str = "dated_names.tsv") -> list[Name]:
    """Parse the name list; raise ValueError naming the line of any malformed row.

    Examples
    --------
    >>> names = parse_names("id\\tpattern\\tkind\\tnote\\nacme\\t\\\\bAcme\\\\b\\tcompany\\t\\n")
    >>> names[0].id, bool(names[0].pattern.search("Acme said")), bool(names[0].pattern.search("acme"))
    ('acme', True, False)
    """
    names: list[Name] = []
    header_seen = False
    for lineno, raw in enumerate(text.splitlines(), start=1):
        if not raw.strip() or raw.startswith("#"):
            continue
        fields = raw.split("\t")
        if not header_seen:
            if tuple(fields) != COLUMNS:
                raise ValueError(f"{origin}:{lineno}: header must be {COLUMNS}")
            header_seen = True
            continue
        if len(fields) != len(COLUMNS) or not all(f.strip() for f in fields[:3]):
            raise ValueError(f"{origin}:{lineno}: expected id, pattern, kind and a note column")
        nid, pattern, kind, note = fields
        if kind not in KINDS:
            raise ValueError(
                f"{origin}:{lineno}: kind must be one of {sorted(KINDS)}, got {kind!r}"
            )
        if any(n.id == nid for n in names):
            raise ValueError(f"{origin}:{lineno}: duplicate id {nid!r}")
        try:
            compiled = re.compile(pattern)
        except re.error as exc:
            raise ValueError(f"{origin}:{lineno}: id {nid!r}: bad pattern: {exc}") from exc
        names.append(Name(nid, compiled, kind, note))
    if not names:
        raise ValueError(f"{origin}: no names listed")
    return names


def load_names(path: Path = NAMES) -> list[Name]:
    """Read and parse the name list; raise ValueError when it is missing or malformed.

    Examples
    --------
    >>> any(n.id == "openai" for n in load_names())
    True
    """
    if not path.is_file():
        raise ValueError(f"name list not found: {path}")
    return parse_names(path.read_text(encoding="utf-8"), origin=str(path))


def scanned_files(root: Path) -> list[Path]:
    """Return the chapter and demo files under *root*, sorted; raise ValueError if a folder is gone.

    Examples
    --------
    >>> any(p.name.endswith("_demo.json") for p in scanned_files(REPO))
    True
    """
    content, data = root / "src" / "content", root / "src" / "data"
    missing = [str(p) for p in (content, data) if not p.is_dir()]
    if missing:
        raise ValueError(f"scanned folder(s) missing: {', '.join(missing)}")
    chapters = [
        p
        for p in content.rglob("*")
        if p.suffix in {".md", ".mdx"}
        and p.is_file()
        and p.relative_to(content).parts[0] not in NON_CHAPTER_DIRS
        and len(p.relative_to(content).parts) > 1
    ]
    return sorted(chapters + list(data.glob("*_demo.json")))


def visible_lines(text: str, is_json: bool) -> list[tuple[int, str]]:
    """Return (line number, text) for the lines the rule applies to, with URLs removed.

    Drops DatedCallout blocks, the ``sources``/``provenance`` frontmatter keys, import lines and
    ``names-ok`` lines (see the module docstring).

    Examples
    --------
    >>> src = "---\\ntitle: x\\nsources:\\n  - {label: OpenAI}\\n---\\nA\\n<DatedCallout asOf='x'>\\nB\\n</DatedCallout>\\nC"
    >>> [n for n, _ in visible_lines(src, is_json=False)]
    [2, 6, 10]
    """
    lines = text.splitlines()
    kept: list[tuple[int, str]] = []
    in_frontmatter = not is_json and bool(lines) and lines[0].strip() == "---"
    skip_key = False
    in_callout = False
    for lineno, line in enumerate(lines, start=1):
        if in_frontmatter:
            if lineno == 1:
                continue
            if line.strip() == "---":
                in_frontmatter = False
                continue
            key = TOP_KEY.match(line)
            if key:
                skip_key = key.group(1) in SKIPPED_FRONTMATTER_KEYS
            if not skip_key:
                kept.append((lineno, URL.sub("", line)))
            continue
        if in_callout or OPEN_TAG.search(line):
            in_callout = not CLOSE_TAG.search(line)
            continue
        if line.lstrip().startswith("import ") or ALLOW.search(line):
            continue
        kept.append((lineno, URL.sub("", line)))
    return kept


def scan(root: Path, names: list[Name]) -> list[tuple[str, int, str, str]]:
    """Return (path, line, name id, matched text) for every listed name outside a callout.

    Examples
    --------
    >>> import tempfile
    >>> root = Path(tempfile.mkdtemp())
    >>> (root / "src/data").mkdir(parents=True); (root / "src/content/g").mkdir(parents=True)
    >>> _ = (root / "src/content/g/a.mdx").write_text("OpenAI says\\n")
    >>> scan(root, load_names())
    [('src/content/g/a.mdx', 1, 'openai', 'OpenAI')]
    """
    hits: list[tuple[str, int, str, str]] = []
    for path in scanned_files(root):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        for lineno, line in visible_lines(text, is_json=path.suffix == ".json"):
            for name in names:
                hits.extend((rel, lineno, name.id, m.group(0)) for m in name.pattern.finditer(line))
    return hits


def load_baseline(path: Path, known_ids: set[str]) -> Counter[tuple[str, str]]:
    """Read ``path<TAB>id<TAB>count`` rows; raise ValueError on a malformed row or unknown id.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "b.tsv"
    >>> _ = f.write_text("# c\\nsrc/content/g/a.mdx\\topenai\\t3\\n")
    >>> load_baseline(f, {"openai"})[("src/content/g/a.mdx", "openai")]
    3
    """
    if not path.is_file():
        raise ValueError(f"baseline file not found: {path}")
    rows: Counter[tuple[str, str]] = Counter()
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip() or raw.startswith("#"):
            continue
        fields = raw.split("\t")
        if len(fields) != 3 or not fields[2].isdigit() or int(fields[2]) < 1:
            raise ValueError(f"{path}:{lineno}: expected 'path<TAB>id<TAB>count' with count >= 1")
        if fields[1] not in known_ids:
            raise ValueError(f"{path}:{lineno}: unknown id {fields[1]!r}")
        if (fields[0], fields[1]) in rows:
            raise ValueError(f"{path}:{lineno}: duplicate row for {fields[0]} {fields[1]}")
        rows[(fields[0], fields[1])] = int(fields[2])
    return rows


def compare(
    hits: list[tuple[str, int, str, str]], baseline: Counter[tuple[str, str]]
) -> tuple[list[tuple[str, str, int, int]], list[tuple[str, str, int, int]]]:
    """Return (over, stale): (path, id, found, allowed) rows above and below the baseline.

    Examples
    --------
    >>> hits = [("a.mdx", 1, "openai", "OpenAI"), ("a.mdx", 2, "openai", "OpenAI")]
    >>> compare(hits, Counter({("a.mdx", "openai"): 1}))
    ([('a.mdx', 'openai', 2, 1)], [])
    >>> compare(hits[:1], Counter({("a.mdx", "openai"): 2}))
    ([], [('a.mdx', 'openai', 1, 2)])
    """
    found = Counter((rel, nid) for rel, _, nid, _ in hits)
    over = [
        (r, n, c, baseline[(r, n)]) for (r, n), c in sorted(found.items()) if c > baseline[(r, n)]
    ]
    stale = [
        (r, n, found[(r, n)], c) for (r, n), c in sorted(baseline.items()) if found[(r, n)] < c
    ]
    return over, stale


def write_shrunk_baseline(path: Path, baseline: Counter[tuple[str, str]], hits: list) -> int:
    """Rewrite *path* with each count lowered to what is found; return the number of rows changed.

    Never raises a count and never adds a row, so it cannot bless a new hit.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "b.tsv"
    >>> write_shrunk_baseline(f, Counter({("a.mdx", "openai"): 2}), [("a.mdx", 1, "openai", "OpenAI")])
    1
    >>> f.read_text().splitlines()[-1]
    'a.mdx\\topenai\\t1'
    """
    found = Counter((rel, nid) for rel, _, nid, _ in hits)
    header = (
        [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.startswith("#")]
        if path.is_file()
        else []
    )
    rows, changed = [], 0
    for (rel, nid), allowed in sorted(baseline.items()):
        keep = min(allowed, found[(rel, nid)])
        changed += keep != allowed
        if keep:
            rows.append(f"{rel}\t{nid}\t{keep}")
    path.write_text("\n".join(header + rows) + "\n", encoding="utf-8")
    return changed


def main(argv: list[str] | None = None) -> int:
    """Scan, compare with the baseline if given, print every problem and return the exit code.

    Examples
    --------
    >>> import tempfile
    >>> root = Path(tempfile.mkdtemp())
    >>> (root / "src/data").mkdir(parents=True); (root / "src/content/g").mkdir(parents=True)
    >>> main(["--root", str(root)])  # doctest: +ELLIPSIS
    dated-names: 0 hit(s) ...
    0
    """
    parser = argparse.ArgumentParser(description="Company and model names only in <DatedCallout>.")
    parser.add_argument("--root", type=Path, default=REPO, help="repository root to scan")
    parser.add_argument("--baseline", type=Path, help="tolerated hits, path<TAB>id<TAB>count")
    parser.add_argument(
        "--shrink-baseline", action="store_true", help="lower baseline counts to what is found"
    )
    args = parser.parse_args(argv)
    if args.shrink_baseline and not args.baseline:
        parser.error("--shrink-baseline needs --baseline")
    try:
        names = load_names()
        hits = scan(args.root, names)
        baseline = (
            load_baseline(args.baseline, {n.id for n in names}) if args.baseline else Counter()
        )
    except ValueError as exc:
        print(f"dated-names: {exc}", file=sys.stderr)
        return 2
    if args.shrink_baseline:
        changed = write_shrunk_baseline(args.baseline, baseline, hits)
        print(f"dated-names: lowered {changed} baseline row(s) in {args.baseline}")
        baseline = load_baseline(args.baseline, {n.id for n in names})
    over, stale = compare(hits, baseline)
    over_keys = {(r, n) for r, n, _, _ in over}
    for rel, lineno, nid, text in hits:
        if (rel, nid) in over_keys:
            print(f"{rel}:{lineno}: {nid}: {text!r} outside <DatedCallout>")
    for rel, nid, found, allowed in over:
        print(f"dated-names: {rel}: {nid} found {found}, baseline allows {allowed}")
    for rel, nid, found, allowed in stale:
        print(
            f"dated-names: stale baseline row {rel}\t{nid}: allows {allowed}, found {found} "
            "(run with --shrink-baseline)"
        )
    print(
        f"dated-names: {len(hits)} hit(s) of {len(names)} names; {len(over)} file/name pair(s) "
        f"over the baseline; {len(stale)} stale baseline row(s)"
    )
    return 1 if over or stale else 0


if __name__ == "__main__":
    sys.exit(main())
