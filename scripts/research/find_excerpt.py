#!/usr/bin/env python3
"""Find the byte-exact excerpt of a cached page that matches a phrase as a reader sees it.

Cached HTML keeps its markup, so the sentence a reader sees ("The temperature parameter is
removed") is stored as ``The <code>temperature</code> parameter is removed``. A ledger excerpt
must be a substring of the cached text, markup included. This tool takes the visible phrase,
skips tags and matches any run of whitespace, and prints the raw span to paste into a claims
file, with the ``occurrence`` number to give when the span repeats.

Usage::

    python3 scripts/research/find_excerpt.py URL "visible phrase" \\
        [--manifest docs/research/existing_guides_refresh/cache_manifest.yml] \\
        [--manifest docs/research/existing_guides_refresh/staging/<guide>_cache_manifest.yml]

Exit 0 when the phrase is found, 1 when it is not, 2 on bad input.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

DEFAULT_MANIFEST = Path("docs/research/existing_guides_refresh/cache_manifest.yml")


def visible_text(raw: str) -> tuple[str, list[int]]:
    """Return *raw* with each tag replaced by one space, and the raw offset of each character.

    Examples
    --------
    >>> text, pos = visible_text("a <b>c</b>")
    >>> text, pos
    ('a  c ', [0, 1, 2, 5, 6])
    """
    chars: list[str] = []
    pos: list[int] = []
    i = 0
    while i < len(raw):
        if raw[i] == "<":
            j = raw.find(">", i)
            if j != -1:
                chars.append(" ")
                pos.append(i)
                i = j + 1
                continue
        chars.append(raw[i])
        pos.append(i)
        i += 1
    return "".join(chars), pos


def raw_spans(raw: str, phrase: str, limit: int = 5) -> list[tuple[str, int, int]]:
    """Return (raw span, its occurrence number, total occurrences) for each visible match.

    Words of *phrase* match across any whitespace and any tags between them. The occurrence
    number counts matches of the raw span itself, which is what the ledger's ``occurrence``
    means.

    Examples
    --------
    >>> page = "<p>The <code>temperature</code> param.</p><meta content='The temperature param.'>"
    >>> raw_spans(page, "The temperature param.")
    [('The <code>temperature</code> param.', 1, 1)]
    >>> raw_spans("x. x.", "x.")
    [('x.', 1, 2), ('x.', 2, 2)]
    >>> raw_spans("<code>top_p</code>, and", "top_p, and")
    [('top_p</code>, and', 1, 1)]
    """
    words = phrase.split()
    if not words:
        raise ValueError("phrase is empty")
    text, pos = visible_text(raw)
    # A tag inside a word ("<code>top_p</code>,") leaves a space before the comma, so the
    # characters of a word may be separated by whitespace too.
    pattern = re.compile(r"\s+".join(r"\s*".join(re.escape(c) for c in w) for w in words))
    found = []
    for m in pattern.finditer(text):
        start, end = pos[m.start()], pos[m.end() - 1] + 1
        span = raw[start:end]
        found.append((span, raw[:end].count(span), raw.count(span)))
        if len(found) >= limit:
            break
    return found


def cached_text(url: str, manifests: list[Path]) -> str:
    """Return the newest cached text of *url* found in *manifests*; raise ValueError if none.

    Examples
    --------
    >>> cached_text("https://nowhere.invalid/", [])  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    best = None
    for manifest in manifests:
        if not manifest.is_file():
            raise ValueError(f"manifest not found: {manifest}")
        doc = yaml.safe_load(manifest.read_text(encoding="utf-8")) or {}
        root = Path(str(doc.get("cache_root", "~/Claude/research_cache"))).expanduser()
        for entry in doc.get("entries") or []:
            if entry.get("source_url") == url:
                if best is None or str(entry["fetched_at"]) >= str(best[0]["fetched_at"]):
                    best = (entry, root)
    if best is None:
        raise ValueError(f"{url} is in none of: {', '.join(map(str, manifests)) or '(none)'}")
    entry, root = best
    return (root / entry["text_path"]).read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """Print each raw span matching the phrase, JSON-quoted, with its occurrence.

    Examples
    --------
    >>> main(["https://nowhere.invalid/", "x", "--manifest", "/nonexistent.yml"])
    2
    """
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("url")
    parser.add_argument("phrase", help="the words as a reader sees them on the page")
    parser.add_argument("--manifest", type=Path, action="append", default=None)
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args(argv)
    manifests = args.manifest or [DEFAULT_MANIFEST]
    try:
        spans = raw_spans(cached_text(args.url, manifests), args.phrase, args.limit)
    except (ValueError, OSError) as exc:
        print(f"find-excerpt: {exc}", file=sys.stderr)
        return 2
    if not spans:
        print(f"find-excerpt: not found in the cached text of {args.url}", file=sys.stderr)
        return 1
    for span, which, total in spans:
        print(f"excerpt: {json.dumps(span, ensure_ascii=False)}")
        print(f"  occurrence: {which}  (of {total}; give it when total > 1)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
