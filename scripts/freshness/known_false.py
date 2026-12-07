#!/usr/bin/env python3
"""Fail when the guides repeat a statement already found false.

Each row of ``known_false.tsv`` holds one phrase that was deleted or corrected, as a regular
expression (matched case-insensitively, line by line), with the old sentence it must match (its
fixture), the page that settles it, and a note. ``CORRECTIONS.md`` records the full history; this
file is its enforceable short list.

The scan reads every Markdown, MDX and Astro file and every demo JSON file under the content roots,
and reports each match by file, line and row id. In a ``ScenarioQuiz`` JSON file the lines inside a
``"candidates": [...]`` array are skipped: a wrong option states a misconception on purpose, while
the ``correct``, ``explanation`` and ``principle`` fields are scanned.

``--self-test`` checks that every pattern still matches its own fixture, so a pattern edited into
uselessness fails loudly instead of passing silently.

``--baseline FILE`` names tolerated hits (``path<TAB>id`` rows). A tolerated hit is reported but does
not fail; a hit not in the baseline fails; and a baseline row that no longer matches anything also
fails, so a baseline can only shrink. The repository needs none since Wave 1 (2026-12-07) corrected
the June chapters; the option stays for bringing in a corpus written before the lint.

Exit codes: 0 clean; 1 a known-false phrase is present, a fixture no longer matches its pattern, or
a baseline row is stale; 2 the phrase file, the baseline or a content root is missing or malformed.

Adapted from claude-books ``scripts/freshness/known_false.py`` (2026-11-15).
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PHRASES = Path(__file__).resolve().with_name("known_false.tsv")
CONTENT_ROOTS = ("src/content", "src/data", "src/pages", "companion")
SUFFIXES = frozenset({".md", ".mdx", ".astro", ".json"})
COLUMNS = ("id", "pattern", "fixture", "source", "note")
CANDIDATES_OPEN = re.compile(r'^\s*"candidates"\s*:\s*\[')


@dataclass(frozen=True)
class Phrase:
    """One known-false phrase: its id, compiled pattern, fixture sentence, source and note."""

    id: str
    pattern: re.Pattern[str]
    fixture: str
    source: str
    note: str


def parse_phrases(text: str, origin: str = "known_false.tsv") -> list[Phrase]:
    """Parse the phrase file's text; raise ValueError naming the line of any malformed row.

    Blank lines and lines starting with ``#`` are skipped. The first other line is the header.

    Examples
    --------
    >>> rows = parse_phrases("id\\tpattern\\tfixture\\tsource\\tnote\\nx\\tfoo\\tsay foo\\thttps://e\\tn\\n")
    >>> rows[0].id, bool(rows[0].pattern.search("FOO"))
    ('x', True)
    """
    phrases: list[Phrase] = []
    header_seen = False
    ids: set[str] = set()
    for lineno, raw in enumerate(text.splitlines(), start=1):
        if not raw.strip() or raw.startswith("#"):
            continue
        fields = raw.split("\t")
        if not header_seen:
            if tuple(fields) != COLUMNS:
                raise ValueError(
                    f"{origin}:{lineno}: header must be {COLUMNS}, found {tuple(fields)}"
                )
            header_seen = True
            continue
        if len(fields) != len(COLUMNS) or not all(f.strip() for f in fields):
            raise ValueError(
                f"{origin}:{lineno}: expected {len(COLUMNS)} non-empty tab-separated fields, "
                f"found {len(fields)}"
            )
        pid, pattern, fixture, source, note = fields
        if pid in ids:
            raise ValueError(f"{origin}:{lineno}: duplicate id {pid!r}")
        try:
            compiled = re.compile(pattern, re.IGNORECASE)
        except re.error as exc:
            raise ValueError(f"{origin}:{lineno}: id {pid!r}: bad pattern: {exc}") from exc
        ids.add(pid)
        phrases.append(Phrase(pid, compiled, fixture, source, note))
    if not phrases:
        raise ValueError(f"{origin}: no phrases (a header and at least one row are required)")
    return phrases


def load_phrases(path: Path = PHRASES) -> list[Phrase]:
    """Read and parse the phrase file; raise ValueError when it is missing or malformed.

    Examples
    --------
    >>> all(p.pattern.search(p.fixture) for p in load_phrases())
    True
    """
    if not path.is_file():
        raise ValueError(f"phrase file not found: {path}")
    return parse_phrases(path.read_text(encoding="utf-8"), origin=str(path))


def self_test(phrases: list[Phrase]) -> list[str]:
    """Return the ids whose pattern no longer matches its own fixture (empty when all match).

    Examples
    --------
    >>> self_test(load_phrases())
    []
    """
    return [p.id for p in phrases if not p.pattern.search(p.fixture)]


def content_files(root: Path) -> list[Path]:
    """Return the scanned files under the content roots, sorted.

    Raises ValueError naming any content root that is missing, so a moved folder cannot shrink the
    scan without notice.

    Examples
    --------
    >>> any(p.suffix == ".mdx" for p in content_files(REPO))
    True
    """
    missing = [rel for rel in CONTENT_ROOTS if not (root / rel).is_dir()]
    if missing:
        raise ValueError(f"content root(s) missing under {root}: {', '.join(missing)}")
    files: list[Path] = []
    for rel in CONTENT_ROOTS:
        for path in (root / rel).rglob("*"):
            if path.suffix in SUFFIXES and path.is_file() and "node_modules" not in path.parts:
                files.append(path)
    return sorted(files)


def scanned_lines(path: Path) -> list[tuple[int, str]]:
    """Return (line number, text) for the lines of *path* that the scan reads.

    In a JSON file, the lines of a ``"candidates": [...]`` array are left out (quiz distractors).

    Examples
    --------
    >>> import tempfile, os
    >>> d = tempfile.mkdtemp(); p = Path(d) / "q.json"
    >>> _ = p.write_text('{\\n "candidates": [\\n  "wrong",\\n  "right"\\n ],\\n "correct": "right"\\n}\\n')
    >>> [n for n, _ in scanned_lines(p)]
    [1, 6, 7]
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    if path.suffix != ".json":
        return list(enumerate(lines, start=1))
    kept: list[tuple[int, str]] = []
    depth = 0
    for lineno, line in enumerate(lines, start=1):
        if depth == 0 and CANDIDATES_OPEN.match(line):
            depth = line.count("[") - line.count("]")
            continue
        if depth > 0:
            depth += line.count("[") - line.count("]")
            continue
        kept.append((lineno, line))
    return kept


def scan(root: Path, phrases: list[Phrase]) -> list[tuple[str, int, str]]:
    """Return (path relative to root, line number, phrase id) for every match, in file order.

    Examples
    --------
    >>> import tempfile
    >>> root = Path(tempfile.mkdtemp())
    >>> for rel in CONTENT_ROOTS: (root / rel).mkdir(parents=True)
    >>> phrase = load_phrases()[0]
    >>> _ = (root / "src/content/x.mdx").write_text("ok\\n" + phrase.fixture + "\\n")
    >>> scan(root, [phrase]) == [("src/content/x.mdx", 2, phrase.id)]
    True
    """
    hits: list[tuple[str, int, str]] = []
    for path in content_files(root):
        rel = path.relative_to(root).as_posix()
        for lineno, line in scanned_lines(path):
            hits.extend((rel, lineno, p.id) for p in phrases if p.pattern.search(line))
    return hits


def load_baseline(path: Path, known_ids: set[str]) -> set[tuple[str, str]]:
    """Read ``path<TAB>id`` rows; raise ValueError on a malformed row or an unknown id.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "b.tsv"
    >>> _ = f.write_text("# note\\nsrc/content/a.mdx\\tx\\n")
    >>> sorted(load_baseline(f, {"x"}))
    [('src/content/a.mdx', 'x')]
    """
    if not path.is_file():
        raise ValueError(f"baseline file not found: {path}")
    rows: set[tuple[str, str]] = set()
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip() or raw.startswith("#"):
            continue
        fields = raw.split("\t")
        if len(fields) != 2 or not all(f.strip() for f in fields):
            raise ValueError(f"{path}:{lineno}: expected 'path<TAB>id'")
        if fields[1] not in known_ids:
            raise ValueError(f"{path}:{lineno}: unknown id {fields[1]!r}")
        rows.add((fields[0], fields[1]))
    return rows


def main(argv: list[str] | None = None) -> int:
    """Run the self-test, then the scan; print every problem and return the exit code.

    Examples
    --------
    >>> main(["--self-test"])  # doctest: +ELLIPSIS
    known-false: ... fixtures match their patterns
    0
    """
    parser = argparse.ArgumentParser(description="Fail on statements already found false.")
    parser.add_argument("--root", type=Path, default=REPO, help="repository root to scan")
    parser.add_argument(
        "--self-test", action="store_true", help="only check that each fixture matches"
    )
    parser.add_argument("--baseline", type=Path, help="tolerated hits, path<TAB>id per row")
    args = parser.parse_args(argv)
    try:
        phrases = load_phrases()
    except ValueError as exc:
        print(f"known-false: {exc}", file=sys.stderr)
        return 2
    broken = self_test(phrases)
    for pid in broken:
        print(f"known-false: fixture of {pid!r} no longer matches its pattern", file=sys.stderr)
    if broken:
        return 1
    if args.self_test:
        print(f"known-false: {len(phrases)} fixtures match their patterns")
        return 0
    try:
        hits = scan(args.root, phrases)
        baseline = load_baseline(args.baseline, {p.id for p in phrases}) if args.baseline else set()
    except ValueError as exc:
        print(f"known-false: {exc}", file=sys.stderr)
        return 2
    notes = {p.id: (p.note, p.source) for p in phrases}
    failing = 0
    for rel, lineno, pid in hits:
        note, source = notes[pid]
        tag = "baselined" if (rel, pid) in baseline else "NEW"
        failing += tag == "NEW"
        print(f"{rel}:{lineno}: {pid} [{tag}]: {note} ({source})")
    stale = sorted(baseline - {(rel, pid) for rel, _, pid in hits})
    for rel, pid in stale:
        print(f"known-false: stale baseline row (no longer matches; delete it): {rel}\t{pid}")
    print(
        f"known-false: {len(hits)} match(es) of {len(phrases)} phrases under {args.root}; "
        f"{failing} not baselined; {len(stale)} stale baseline row(s)"
    )
    return 1 if failing or stale else 0


if __name__ == "__main__":
    sys.exit(main())
