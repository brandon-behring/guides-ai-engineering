#!/usr/bin/env python3
"""Check that every source a chapter cites is in the evidence ledger (CLAUDE.md rules 1 and 3).

A chapter cites sources in three places: its frontmatter ``sources:`` (one row per ledger entry it
relies on), the ``href`` of each ``<DatedCallout>``, and any Markdown link inside a callout's body
(a callout that covers two vendors links the second one there). All must be ``source_url`` values
of an entry in ``evidence_ledger.yml``. The check reads only committed files, so CI can run it; the
citation audit (which needs the page cache) runs locally.

Usage::

    python3 scripts/research/check_chapter_sources.py [--guide G ...]
        [--ledger docs/research/existing_guides_refresh/evidence_ledger.yml ...]

Exit 0 when every cited URL is in a ledger, 1 when one is not, 2 on unreadable input.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

CONTENT = Path("src/content")
DEFAULT_LEDGERS = [Path("docs/research/existing_guides_refresh/evidence_ledger.yml")]
CALLOUT_HREF = re.compile(r"<DatedCallout\b[^>]*?\bhref=\"([^\"]+)\"", re.S)
CALLOUT_BLOCK = re.compile(r"<DatedCallout\b.*?</DatedCallout>", re.S)
BODY_LINK = re.compile(r"\]\((https?://[^)\s]+)\)")


def ledger_urls(paths: list[Path]) -> set[str]:
    """Return every ``source_url`` in the given evidence ledgers.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "l.yml"
    >>> _ = f.write_text("entries:\\n- {source_url: 'https://a'}\\n- {source_url: 'https://b'}\\n")
    >>> sorted(ledger_urls([f]))
    ['https://a', 'https://b']
    """
    urls: set[str] = set()
    for path in paths:
        if not path.is_file():
            raise ValueError(f"ledger not found: {path}")
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        urls.update(str(e["source_url"]) for e in doc.get("entries") or [])
    return urls


def cited_urls(text: str) -> list[tuple[int, str, str]]:
    """Return (line, where, url) for each frontmatter source, DatedCallout href and callout link.

    The line is that of the URL itself, so a multi-line callout points at its ``href``.

    Examples
    --------
    >>> doc = ('---\\ntitle: x\\nsources:\\n  - { tier: T1, url: "https://a", label: "A" }\\n'
    ...        '---\\n\\n<DatedCallout asOf="2026-01-01" source="B"\\n  href="https://b">\\nx\\n'
    ...        '</DatedCallout>\\n')
    >>> cited_urls(doc)
    [(4, 'sources', 'https://a'), (8, 'DatedCallout', 'https://b')]
    >>> body = ('<DatedCallout asOf="2026-01-01" source="C" href="https://c">\\n'
    ...         'see [D](https://d)\\n</DatedCallout>\\n[E](https://e)')
    >>> cited_urls(body)  # [E] is outside the callout, so it is not a citation
    [(1, 'DatedCallout', 'https://c'), (2, 'callout link', 'https://d')]
    """
    found: list[tuple[int, str, str]] = []
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        front = yaml.safe_load(m.group(1)) or {}
        for row in front.get("sources") or []:
            url = row.get("url") if isinstance(row, dict) else row
            line = next(
                (i for i, ln in enumerate(text.splitlines(), 1) if url and str(url) in ln), 0
            )
            found.append((line, "sources", str(url)))
    for c in CALLOUT_HREF.finditer(text):
        found.append((text.count("\n", 0, c.start(1)) + 1, "DatedCallout", c.group(1)))
    for block in CALLOUT_BLOCK.finditer(text):
        for link in BODY_LINK.finditer(block.group(0)):
            at = block.start() + link.start(1)
            found.append((text.count("\n", 0, at) + 1, "callout link", link.group(1)))
    return found


def check(guides: list[str], ledgers: list[Path], content: Path = CONTENT) -> list[str]:
    """Return one problem line per cited URL that no ledger holds.

    Examples
    --------
    >>> check(["no-such-guide"], [], Path("/nonexistent"))
    ['/nonexistent/no-such-guide: no chapters found']
    """
    known = ledger_urls(ledgers)
    problems: list[str] = []
    for guide in guides:
        files = sorted((content / guide).glob("*.mdx"))
        if not files:
            problems.append(f"{content / guide}: no chapters found")
        for path in files:
            for line, where, url in cited_urls(path.read_text(encoding="utf-8")):
                if url not in known:
                    problems.append(f"{path}:{line}: {where} cites {url}, which is in no ledger")
    return problems


def main(argv: list[str] | None = None) -> int:
    """Print every unledgered citation; return 0, 1 or 2.

    Examples
    --------
    >>> main(["--ledger", "/nonexistent.yml"])
    2
    """
    parser = argparse.ArgumentParser(description="Chapter citations must be in a ledger.")
    parser.add_argument("--guide", action="append", default=None, help="default: every guide")
    parser.add_argument("--ledger", type=Path, action="append", default=None)
    args = parser.parse_args(argv)
    guides = args.guide or sorted(
        p.name for p in CONTENT.iterdir() if p.is_dir() and p.name != "frontmatter"
    )
    try:
        problems = check(guides, args.ledger or DEFAULT_LEDGERS)
    except (ValueError, OSError, yaml.YAMLError) as exc:
        print(f"chapter-sources: {exc}", file=sys.stderr)
        return 2
    for problem in problems:
        print(problem)
    print(
        f"chapter-sources: {len(problems)} citation(s) outside the ledger in {len(guides)} guide(s)"
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
