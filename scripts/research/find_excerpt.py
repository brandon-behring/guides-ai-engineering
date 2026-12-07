#!/usr/bin/env python3
"""Find the byte-exact excerpt of a cached page that matches a phrase as a reader sees it.

Cached HTML keeps its markup, so the sentence a reader sees ("The temperature parameter is
removed") is stored as ``The <code>temperature</code> parameter is removed``. A ledger excerpt
must be a substring of the cached text, markup included. This tool takes the visible phrase,
skips tags and comments, matches any run of whitespace between words and an HTML character
reference (``&amp;``, ``&#39;``, ``&nbsp;``) for the character it stands for, and prints the raw
span to paste into a claims file, with the ``occurrence`` number to give when the span repeats.

The cached file is read as bytes and decoded, never with newline translation, so a span from a
page saved with CRLF line endings keeps its ``\\r\\n``. Script and style text is searched too,
since a page that needs JavaScript often holds its only copy of the content there, but such a
match is listed after the visible ones and labelled. Paths resolve as research_toolkit resolves
them: a relative ``cache_root`` or ``text_path`` is relative to its manifest's folder.

Usage::

    python3 scripts/research/find_excerpt.py URL "visible phrase" \\
        [--manifest docs/research/existing_guides_refresh/cache_manifest.yml] \\
        [--manifest docs/research/existing_guides_refresh/staging/<guide>_cache_manifest.yml]

Exit 0 when the phrase is found, 1 when it is not, 2 on bad input.
"""

from __future__ import annotations

import argparse
import html.entities
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_ledger import cache_path, newest_captures, read_manifest  # noqa: E402

DEFAULT_MANIFEST = (
    Path(__file__).resolve().parents[2] / "docs/research/existing_guides_refresh/cache_manifest.yml"
)
# A tag becomes this character in the visible text: it may sit inside a word ("<code>top_p</code>,")
# or between words, while real whitespace may only sit between words.
TAG = "\x00"
HIDDEN = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.I | re.S)
# Each character a named reference stands for, with its names (HTML5, ";" forms only).
ENTITY_NAMES: dict[str, list[str]] = {}
for _name, _char in html.entities.html5.items():
    if _name.endswith(";") and len(_char) == 1:
        ENTITY_NAMES.setdefault(_char, []).append(_name)
# Characters YAML reads as a line break or refuses inside a scalar; printed escaped.
YAML_UNSAFE = re.compile("[\x7f-\x9f\u2028\u2029\ufeff\ufffe\uffff]")


def markup_end(raw: str, i: int) -> int:
    """Return the index just past the tag or comment that starts at ``raw[i] == "<"``, or -1.

    A ``<`` not followed by a letter, ``/``, ``!`` or ``?`` is text, as in HTML; a ``>`` inside
    a quoted attribute value does not end the tag; a comment ends at ``-->``.

    Examples
    --------
    >>> markup_end('<a title="x > y">', 0), markup_end("a < b", 2), markup_end("<!-- > -->", 0)
    (17, -1, 10)
    """
    if raw.startswith("<!--", i):
        j = raw.find("-->", i + 4)
        return -1 if j == -1 else j + 3
    if i + 1 >= len(raw) or not (
        raw[i + 1].isascii() and (raw[i + 1].isalpha() or raw[i + 1] in "/!?")
    ):
        return -1
    quote, after_equals = "", False
    for j in range(i + 1, len(raw)):
        c = raw[j]
        if quote:
            if c == quote:
                quote = ""
        elif c == ">":
            return j + 1
        elif c in "\"'" and after_equals:
            quote = c
        if not quote and not c.isspace():
            after_equals = c == "="
    return -1


def visible_text(raw: str) -> tuple[str, list[int]]:
    """Return *raw* with each tag and comment replaced by one NUL, and each character's offset.

    Examples
    --------
    >>> text, pos = visible_text("a <b>c</b>")
    >>> text, pos
    ('a \\x00c\\x00', [0, 1, 2, 5, 6])
    >>> visible_text('x < y <i title="1 > 0">z</i>')[0]
    'x < y \\x00z\\x00'
    """
    chars: list[str] = []
    pos: list[int] = []
    i = 0
    while i < len(raw):
        end = markup_end(raw, i) if raw[i] == "<" else -1
        chars.append(TAG if end != -1 else raw[i])
        pos.append(i)
        i = end if end != -1 else i + 1
    return "".join(chars), pos


def char_pattern(c: str) -> str:
    """Return a regex matching *c* or any HTML character reference that stands for it.

    Examples
    --------
    >>> [bool(re.fullmatch(char_pattern("&"), s)) for s in ("&", "&amp;", "&#38;", "&#X26;", "&a")]
    [True, True, True, True, False]
    """
    forms = [re.escape(c)] + [re.escape(f"&{name}") for name in ENTITY_NAMES.get(c, [])]
    forms += [f"&#0*{ord(c)};", f"&#[xX]0*(?i:{ord(c):x});"]
    return "(?:" + "|".join(forms) + ")"


def occurrence(raw: str, span: str, start: int) -> tuple[int, int]:
    """Return (which match of *span* starts at *start*, how many matches there are) in *raw*.

    Matches are counted as build_excerpt_anchor.py counts them: every start, overlapping ones
    included, so the number printed is the ``occurrence`` that anchors this very span.

    Examples
    --------
    >>> occurrence("aaa aaa", "aa", 4)
    (3, 4)
    """
    starts = []
    i = raw.find(span)
    while i != -1:
        starts.append(i)
        i = raw.find(span, i + 1)
    return starts.index(start) + 1, len(starts)


def raw_spans(raw: str, phrase: str, limit: int = 5) -> list[tuple[str, int, int, str]]:
    """Return (raw span, occurrence, total occurrences, hiding element) per visible match.

    Words of *phrase* match across any whitespace, ``&nbsp;`` and tags between them; inside a
    word only tags may intervene, so "nowhere" does not match "now here". A character matches
    its HTML character references too. The occurrence counts matches of the raw span itself,
    which is what the ledger's ``occurrence`` means. The hiding element is ``"script"`` or
    ``"style"`` for a match inside one, which a reader does not see, else ``""``; such matches
    come after the others. At most *limit* matches are returned.

    Examples
    --------
    >>> page = "<p>The <code>temperature</code> param.</p><meta content='The temperature param.'>"
    >>> raw_spans(page, "The temperature param.")
    [('The <code>temperature</code> param.', 1, 1, '')]
    >>> raw_spans("x. x.", "x.")
    [('x.', 1, 2, ''), ('x.', 2, 2, '')]
    >>> raw_spans("<code>top_p</code>, and", "top_p, and")
    [('top_p</code>, and', 1, 1, '')]
    >>> raw_spans("<p>now here</p>", "nowhere")
    []
    >>> raw_spans("<script>var t = 'A & B';</script><p>A &amp; B</p>", "A & B")
    [('A &amp; B', 1, 1, ''), ('A & B', 1, 1, 'script')]
    """
    words = phrase.split()
    if not words:
        raise ValueError("phrase is empty")
    if limit < 1:
        raise ValueError(f"limit must be at least 1, got {limit}")
    text, pos = visible_text(raw)
    within = f"{TAG}*"
    between = rf"(?:[\s{TAG}]|{char_pattern(chr(0xA0))})+"
    pattern = re.compile(between.join(within.join(char_pattern(c) for c in w) for w in words))
    hidden = [(m.start(), m.end(), m.group(1).lower()) for m in HIDDEN.finditer(raw)]
    found = []
    for m in pattern.finditer(text):
        start, end = pos[m.start()], pos[m.end() - 1] + 1
        span = raw[start:end]
        where = next((name for a, b, name in hidden if a <= start < b), "")
        found.append((span, *occurrence(raw, span, start), where))
    found.sort(key=lambda match: match[3] != "")
    return found[:limit]


def cached_text(url: str, manifests: list[Path]) -> str:
    """Return the newest cached text of *url* found in *manifests*, exactly as stored.

    The file is decoded from its bytes, so line endings are kept and every span is a substring
    of the stored file. A revisit record leads to the capture it refers to, and paths resolve
    as research_toolkit resolves them. Raises ValueError when no manifest lists the URL, a
    manifest is malformed, or the text is not UTF-8.

    Examples
    --------
    >>> cached_text("https://nowhere.invalid/", [])  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    best = None
    for manifest in manifests:
        doc = read_manifest(manifest, fields=("source_url", "text_path"))
        hit = newest_captures(doc["entries"]).get(url)
        if hit is not None and (best is None or hit[0] >= best[0]):
            best = (hit[0], cache_path(hit[1]["text_path"], manifest, doc.get("cache_root")))
    if best is None:
        raise ValueError(f"{url} is in none of: {', '.join(map(str, manifests)) or '(none)'}")
    path = best[1]
    try:
        return path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path} is not UTF-8: {exc}") from exc


def yaml_quoted(span: str) -> str:
    """Return *span* as a double-quoted scalar that JSON and YAML both read back unchanged.

    JSON leaves U+2028, U+2029, NEL and other C1 controls raw, and YAML folds or refuses them,
    so they are escaped.

    Examples
    --------
    >>> import yaml
    >>> quoted = yaml_quoted("a\\u2028b\\x85c")
    >>> quoted, yaml.safe_load("x: " + quoted)["x"] == "a\\u2028b\\x85c"
    ('"a\\\\u2028b\\\\u0085c"', True)
    """
    text = json.dumps(span, ensure_ascii=False)
    return YAML_UNSAFE.sub(lambda m: f"\\u{ord(m.group(0)):04x}", text)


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
    if args.limit < 1:
        parser.error(f"--limit must be at least 1, got {args.limit}")
    manifests = args.manifest or [DEFAULT_MANIFEST]
    try:
        spans = raw_spans(cached_text(args.url, manifests), args.phrase, args.limit)
    except (ValueError, OSError) as exc:
        print(f"find-excerpt: {exc}", file=sys.stderr)
        return 2
    if not spans:
        print(f"find-excerpt: not found in the cached text of {args.url}", file=sys.stderr)
        return 1
    for span, which, total, hidden in spans:
        print(f"excerpt: {yaml_quoted(span)}")
        print(f"  occurrence: {which}  (of {total}; give it when total > 1)")
        if hidden:
            print(f"  note: inside a <{hidden}> element, which a reader does not see")
    return 0


if __name__ == "__main__":
    sys.exit(main())
