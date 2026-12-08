#!/usr/bin/env python3
"""Check that every source a chapter cites is in the evidence ledger (CLAUDE.md rules 1 and 3).

A chapter cites sources in three places: its frontmatter ``sources:`` (one row per ledger entry it
relies on), the ``href`` of each ``<DatedCallout>``, and every URL inside a callout's body (a
callout that covers two vendors links the second one there): a Markdown link with or without a
title, a reference link (``[text][ref]`` with its definition anywhere in the file), an autolink
``<https://...>``, a raw ``<a href>`` or a bare URL. All must be ``source_url`` values of an entry
in the evidence ledger of the chapter's own guide (``GUIDE_DOSSIERS``), so a URL that only
another guide's dossier holds fails. A ``<DatedCallout>`` inside a fenced code block, an inline
code span or an MDX comment is an example, not a callout. The check reads only committed files, so
CI can run it; the citation audit (which needs the page cache) runs locally.

What the check cannot read is a problem too, never a skip: front matter that opens with ``---``
but does not parse, a ``<DatedCallout>`` without exactly one https ``href`` written as a string
literal (``"..."``, ``'...'`` or ``{"..."}``), and a callout that is never closed.

Usage::

    python3 scripts/research/check_chapter_sources.py [--guide G ...]
        [--ledger docs/research/existing_guides_refresh/evidence_ledger.yml ...]

Paths default to this repository, wherever the script is run from. Chapters are the ``.md`` and
``.mdx`` files under ``src/content/<guide>/``, subfolders included. ``--ledger`` replaces the
per-guide ledgers with the files named, for every guide checked. A guide folder with no entry in
``GUIDE_DOSSIERS`` is an error: add the dossier whose ledger its chapters cite.

Exit 0 when every chapter passes, 1 when one has a problem, 2 on unreadable input.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
CONTENT = REPO / "src" / "content"
RESEARCH = REPO / "docs" / "research"
# Each guide's citations must be in its own dossier's ledger, at
# docs/research/<dossier>/evidence_ledger.yml (CLAUDE.md rule 1).
GUIDE_DOSSIERS = {
    "evaluation": "existing_guides_refresh",
    "llm-app-engineering": "existing_guides_refresh",
    "production-ai-systems": "existing_guides_refresh",
    "working-with-ai": "existing_guides_refresh",
    "interview-loops": "interview_loops",
    "agent-engineering": "agent_engineering",
}
# The lazy ``??`` tries an empty block first, so "---" then "---" closes at once instead of
# reading on to a later "---" rule in the body.
FRONT_MATTER = re.compile(r"\A\ufeff?---[ \t]*\r?\n(?:(.*?)\r?\n)??---[ \t]*(?:\r?\n|\Z)", re.S)
CALLOUT_OPEN = re.compile(r"<DatedCallout\b")
CALLOUT_CLOSE = re.compile(r"</DatedCallout\s*>")
ATTRIBUTE = re.compile(r"""\s*([A-Za-z_:][\w:.-]*)(?:\s*=\s*("[^"]*"|'[^']*'|\{[^{}]*\}))?""")
STRING_LITERAL = re.compile(r"\"([^\"]*)\"|'([^']*)'|`([^`$]*)`")
BODY_URL = re.compile(r"https?://[^\s<>\"'`]+")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
MDX_COMMENT = re.compile(r"\{/\*.*?\*/\}", re.S)
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)(.*?[^`])\1(?!`)")  # one line, as a mention is
REF_DEFINITION = re.compile(r"^ {0,3}\[([^\]]+)\]:[ \t]*<?([^\s>]+)>?", re.M)
REF_USE = re.compile(r"\[([^\]]+)\]\[([^\]]*)\]|\[([^\]]+)\](?![\[(:])")
CLOSERS = {")": "(", "]": "[", "}": "{"}

Citation = tuple[int, str, str]  # (line, where, url)
Problem = tuple[int, str]  # (line, message)


def ledger_urls(paths: list[Path]) -> set[str]:
    """Return every ``source_url`` in the given evidence ledgers; raise ValueError if malformed.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> f = Path(tmp.name) / "l.yml"
    >>> _ = f.write_text("entries:\\n- {source_url: 'https://a'}\\n- {source_url: 'https://b'}\\n")
    >>> sorted(ledger_urls([f]))
    ['https://a', 'https://b']
    >>> _ = f.write_text("entries:\\n- {url: 'https://a'}\\n")
    >>> ledger_urls([f])  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: ...l.yml: entries[0] has no source_url
    >>> tmp.cleanup()
    """
    urls: set[str] = set()
    for path in paths:
        if not path.is_file():
            raise ValueError(f"ledger not found: {path}")
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        entries = doc.get("entries") if isinstance(doc, dict) else None
        if not isinstance(entries, list):
            raise ValueError(f"{path}: a ledger needs an entries list")
        for n, entry in enumerate(entries):
            url = entry.get("source_url") if isinstance(entry, dict) else None
            if not isinstance(url, str) or not url:
                raise ValueError(f"{path}: entries[{n}] has no source_url")
            urls.add(url)
    return urls


def line_of(text: str, pos: int) -> int:
    """Return the 1-based line of character *pos* in *text*.

    Examples
    --------
    >>> line_of("a\\r\\nb\\nc", 5)
    3
    """
    return text.count("\n", 0, pos) + 1


def front_matter_citations(text: str) -> tuple[list[Citation], list[Problem]]:
    """Return the ``sources:`` URLs of a chapter's front matter, and what could not be read.

    A UTF-8 byte-order mark, CRLF line endings and spaces after a ``---`` fence are accepted.
    Each URL's line is the front-matter line where it stands as a whole token.

    Examples
    --------
    >>> front_matter_citations('\\ufeff---\\r\\nsources:\\r\\n  - "https://a"\\r\\n--- \\r\\n')
    ([(3, 'sources', 'https://a')], [])
    >>> front_matter_citations("---\\ntitle: x\\nsources: []\\n")
    ([], [(1, 'front matter has no closing --- line, so its sources are unread')])
    """
    m = FRONT_MATTER.match(text)
    if m is None:
        if text.lstrip("\ufeff").startswith("---"):
            return [], [(1, "front matter has no closing --- line, so its sources are unread")]
        return [], []
    try:
        front = yaml.safe_load(m.group(1) or "")
    except yaml.YAMLError as exc:
        return [], [(1, f"front matter is not valid YAML, so its sources are unread: {exc}")]
    if front is None:
        return [], []
    if not isinstance(front, dict):
        return [], [(1, "front matter is not a mapping, so its sources are unread")]
    rows = front.get("sources")
    rows = [] if rows is None else rows
    if not isinstance(rows, list):
        return [], [(1, "front matter sources: is not a list, so it is unread")]
    found: list[Citation] = []
    problems: list[Problem] = []
    for n, row in enumerate(rows, 1):
        url = row.get("url") if isinstance(row, dict) else row
        if not isinstance(url, str) or not url:
            problems.append((1, f"sources row {n} has no url"))
            continue
        token = re.compile(re.escape(url) + r"(?![^\s\"',}\]])")
        hit = token.search(text, m.start(1), m.end(1))
        found.append((line_of(text, hit.start() if hit else m.start(1)), "sources", url))
    return found, problems


def tag_end(text: str, i: int) -> int:
    """Return the index just past the ``>`` that ends the tag whose attributes start at *i*.

    A ``>`` inside a quoted value or a ``{...}`` expression does not end the tag. Returns -1 when
    the tag never ends.

    Examples
    --------
    >>> tag_end('<X a="1>2" b={c > d}>body', 2)
    21
    >>> tag_end('<X a="1', 2)
    -1
    """
    quote = None
    depth = 0
    while i < len(text):
        c = text[i]
        if quote:
            if c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == ">" and depth == 0:
            return i + 1
        i += 1
    return -1


def attributes(inner: str) -> list[tuple[str, str | None, int]] | None:
    """Return (name, raw value or None, offset of the value or name) per attribute of a tag.

    Returns None when the text does not parse as JSX attributes (for example a spread).

    Examples
    --------
    >>> attributes(' accessed href = "https://a" b={"x"}')
    [('accessed', None, 1), ('href', '"https://a"', 17), ('b', '{"x"}', 31)]
    >>> attributes(' {...props}') is None
    True
    """
    found: list[tuple[str, str | None, int]] = []
    i = 0
    while inner[i:].strip():
        m = ATTRIBUTE.match(inner, i)
        if m is None:
            return None
        value = m.group(2)
        found.append((m.group(1), value, m.start(2) if value is not None else m.start(1)))
        i = m.end()
    return found


def literal(value: str | None) -> str | None:
    """Return the string an attribute value spells, or None when it is not a string literal.

    Examples
    --------
    >>> literal('"https://a"'), literal("'https://a'"), literal('{ "https://a" }'), literal("{u}")
    ('https://a', 'https://a', 'https://a', None)
    """
    if value is None:
        return None
    if value[0] in "\"'":
        return value[1:-1]
    m = STRING_LITERAL.fullmatch(value[1:-1].strip())
    return next(g for g in m.groups() if g is not None) if m else None


def trim_url(url: str) -> str:
    """Drop the punctuation that ends a sentence or closes Markdown after a URL.

    A closing bracket stays when the URL opened it, as in a Wikipedia disambiguation page.

    Examples
    --------
    >>> trim_url("https://a)."), trim_url("https://w.org/X_(y))"), trim_url("https://a**")
    ('https://a', 'https://w.org/X_(y)', 'https://a')
    """
    while url:
        last = url[-1]
        if last in ".,;:!?*" or (last in CLOSERS and url.count(last) > url.count(CLOSERS[last])):
            url = url[:-1]
        else:
            break
    return url


def href_citations(text: str, start: int, inner: str) -> tuple[list[Citation], list[Problem]]:
    """Return the href of one ``<DatedCallout>`` whose attribute text *inner* starts at *start*.

    Examples
    --------
    >>> href_citations("", 0, " asOf='x' href='https://a'")
    ([(1, 'DatedCallout', 'https://a')], [])
    >>> href_citations("", 0, " href={url}")
    ([], [(1, 'DatedCallout href={url} is not a string literal, so it is unread')])
    """
    line = line_of(text, start)
    attrs = attributes(inner)
    if attrs is None:
        return [], [(line, "DatedCallout attributes do not parse, so its href is unread")]
    hrefs = [(value, offset) for name, value, offset in attrs if name == "href"]
    if len(hrefs) != 1:
        return [], [(line, f"DatedCallout has {len(hrefs)} href attributes; it needs exactly one")]
    value, offset = hrefs[0]
    line = line_of(text, start + offset)
    url = literal(value)
    if url is None:
        return [], [(line, f"DatedCallout href={value} is not a string literal, so it is unread")]
    if not url.startswith("https://"):
        return [], [(line, f"DatedCallout href {url!r} is not an https URL")]
    return [(line, "DatedCallout", url)], []


def code_ranges(text: str) -> list[tuple[int, int]]:
    """Return the (start, end) of each fenced code block, one-line inline code span and MDX comment.

    A ``<DatedCallout>`` inside one is an example or commented out, not a callout. An unclosed
    fence runs to the end of the file, as Markdown renders it.

    Examples
    --------
    >>> doc = "a `<X>` b\\n```mdx\\n<X>\\n```\\n{/* <X> */}\\n"
    >>> [doc[a:b] for a, b in code_ranges(doc)]
    ['```mdx\\n<X>\\n```\\n', '{/* <X> */}', '`<X>`']
    """
    ranges: list[tuple[int, int]] = []
    pos, fence, start = 0, "", 0
    for line in text.splitlines(keepends=True):
        m = FENCE.match(line)
        if not fence and m:
            fence, start = m.group(1), pos
        elif (
            fence
            and m
            and m.group(1)[0] == fence[0]
            and len(m.group(1)) >= len(fence)
            and not line[m.end() :].strip()
        ):
            ranges.append((start, pos + len(line)))
            fence = ""
        pos += len(line)
    if fence:
        ranges.append((start, len(text)))
    fenced = list(ranges)
    for pattern in (MDX_COMMENT, INLINE_CODE):
        ranges += [
            (m.start(), m.end()) for m in pattern.finditer(text) if not inside(m.start(), fenced)
        ]
    return ranges


def inside(pos: int, ranges: list[tuple[int, int]]) -> bool:
    """Return True when *pos* falls in one of *ranges*.

    Examples
    --------
    >>> inside(3, [(0, 2), (3, 5)]), inside(5, [(3, 5)])
    (True, False)
    """
    return any(a <= pos < b for a, b in ranges)


def ref_label(label: str) -> str:
    """Return a link-reference label normalized as Markdown matches it.

    Examples
    --------
    >>> ref_label("  OpenAI\\n Docs ")
    'openai docs'
    """
    return " ".join(label.split()).casefold()


def reference_urls(text: str, skip: list[tuple[int, int]]) -> dict[str, str]:
    """Return {normalized label: url} for each link reference definition outside *skip*.

    The first definition of a label wins, as in Markdown.

    Examples
    --------
    >>> reference_urls("[OAI]: https://a\\n[oai]: https://b\\n", [])
    {'oai': 'https://a'}
    """
    found: dict[str, str] = {}
    for m in REF_DEFINITION.finditer(text):
        if not inside(m.start(), skip):
            found.setdefault(ref_label(m.group(1)), m.group(2))
    return found


def callout_citations(text: str) -> tuple[list[Citation], list[Problem]]:
    """Return each ``<DatedCallout>``'s href and every URL in its body, and what is unreadable.

    Examples
    --------
    >>> callout_citations('<DatedCallout source="a>b"\\n  href="https://c">\\n'
    ...                   'see [D](https://d "t") and <https://e>.\\n</DatedCallout>')
    ... # doctest: +NORMALIZE_WHITESPACE
    ([(2, 'DatedCallout', 'https://c'), (3, 'callout link', 'https://d'),
      (3, 'callout link', 'https://e')], [])
    >>> callout_citations('<DatedCallout asOf="x">\\nbody\\n')  # doctest: +NORMALIZE_WHITESPACE
    ([], [(1, 'DatedCallout has 0 href attributes; it needs exactly one'),
          (1, 'DatedCallout is never closed by </DatedCallout>')])
    >>> callout_citations('<DatedCallout href="https://c">\\nsee [D][d]\\n</DatedCallout>\\n'
    ...                   '[d]: https://d\\n```\\n<DatedCallout>\\n```\\n')
    ([(1, 'DatedCallout', 'https://c'), (2, 'callout link', 'https://d')], [])
    """
    found: list[Citation] = []
    problems: list[Problem] = []
    skip = code_ranges(text)
    references = reference_urls(text, skip)
    opens = [m for m in CALLOUT_OPEN.finditer(text) if not inside(m.start(), skip)]
    closes = [m for m in CALLOUT_CLOSE.finditer(text) if not inside(m.start(), skip)]
    for n, m in enumerate(opens):
        end = tag_end(text, m.end())
        if end == -1:
            problems.append((line_of(text, m.start()), "DatedCallout tag never ends with >"))
            continue
        inner = text[m.end() : end - 1]
        self_closing = inner.rstrip().endswith("/")
        inner = inner.rstrip()[:-1] if self_closing else inner
        hrefs, issues = href_citations(text, m.end(), inner)
        found += hrefs
        problems += issues
        if self_closing:
            continue
        close = next((c for c in closes if c.start() >= end), None)
        next_open = opens[n + 1].start() if n + 1 < len(opens) else len(text)
        if close is None or close.start() > next_open:
            problems.append(
                (line_of(text, m.start()), "DatedCallout is never closed by </DatedCallout>")
            )
        stop = min(close.start() if close else len(text), next_open)
        for u in BODY_URL.finditer(text, end, stop):
            found.append((line_of(text, u.start()), "callout link", trim_url(u.group(0))))
        for r in REF_USE.finditer(text, end, stop):
            label = r.group(3) if r.group(3) is not None else (r.group(2) or r.group(1))
            url = references.get(ref_label(label))
            if url:
                found.append((line_of(text, r.start()), "callout link", url))
    return found, problems


def cited_urls(text: str) -> tuple[list[Citation], list[Problem]]:
    """Return (line, where, url) per frontmatter source, callout href and callout-body URL.

    The second list holds (line, message) for whatever could not be read. A URL's line is that
    of the URL itself, so a multi-line callout points at its ``href``.

    Examples
    --------
    >>> doc = ('---\\ntitle: x\\nsources:\\n  - { tier: T1, url: "https://a", label: "A" }\\n'
    ...        '---\\n\\n<DatedCallout asOf="2026-01-01" source="B"\\n  href="https://b">\\nx\\n'
    ...        '</DatedCallout>\\n')
    >>> cited_urls(doc)
    ([(4, 'sources', 'https://a'), (8, 'DatedCallout', 'https://b')], [])
    >>> body = ('<DatedCallout asOf="2026-01-01" source="C" href="https://c">\\n'
    ...         'see [D](https://d)\\n</DatedCallout>\\n[E](https://e)')
    >>> cited_urls(body)  # [E] is outside the callout, so it is not a citation
    ([(1, 'DatedCallout', 'https://c'), (2, 'callout link', 'https://d')], [])
    """
    front, front_problems = front_matter_citations(text)
    callouts, callout_problems = callout_citations(text)
    return front + callouts, front_problems + callout_problems


def chapter_files(folder: Path) -> list[Path]:
    """Return every ``.md`` and ``.mdx`` file under *folder*, subfolders included, sorted.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> d = Path(tmp.name)
    >>> (d / "sub").mkdir()
    >>> for name in ("01.mdx", "sub/02.md", "img.png"):
    ...     _ = (d / name).write_text("")
    >>> [p.relative_to(d).as_posix() for p in chapter_files(d)]
    ['01.mdx', 'sub/02.md']
    >>> tmp.cleanup()
    """
    return sorted(p for p in folder.rglob("*") if p.suffix in {".md", ".mdx"} and p.is_file())


def shown(path: Path) -> str:
    """Return *path* relative to the repository when it is inside it, else as given.

    Examples
    --------
    >>> shown(REPO / "src" / "content" / "g" / "01.mdx"), shown(Path("/tmp/x.mdx"))
    ('src/content/g/01.mdx', '/tmp/x.mdx')
    """
    return path.relative_to(REPO).as_posix() if path.is_relative_to(REPO) else str(path)


def guide_ledgers(guide: str, research: Path = RESEARCH) -> list[Path]:
    """Return the evidence ledger that a guide's chapters must cite from.

    Parameters
    ----------
    guide : str
        A guide folder name under ``src/content/``.
    research : Path, optional
        The folder of dossiers; defaults to this repository's ``docs/research``.

    Returns
    -------
    list of Path
        The guide's dossier ledger, ``<research>/<dossier>/evidence_ledger.yml``.

    Raises
    ------
    ValueError
        If ``GUIDE_DOSSIERS`` names no dossier for the guide.

    Examples
    --------
    >>> guide_ledgers("interview-loops", Path("r"))
    [PosixPath('r/interview_loops/evidence_ledger.yml')]
    >>> guide_ledgers("new-guide")
    Traceback (most recent call last):
    ValueError: guide 'new-guide' has no dossier in GUIDE_DOSSIERS; add the one its chapters cite
    """
    dossier = GUIDE_DOSSIERS.get(guide)
    if dossier is None:
        raise ValueError(
            f"guide {guide!r} has no dossier in GUIDE_DOSSIERS; add the one its chapters cite"
        )
    return [research / dossier / "evidence_ledger.yml"]


def check(
    guides: list[str],
    ledgers: list[Path] | None,
    content: Path = CONTENT,
    research: Path = RESEARCH,
) -> list[str]:
    """Return one problem line per cited URL its ledger does not hold and per unread citation.

    Parameters
    ----------
    guides : list of str
        Guide folder names under *content*.
    ledgers : list of Path or None
        Ledgers that every guide is checked against; None checks each guide against its own
        dossier's ledger (``guide_ledgers``).
    content : Path, optional
        The content root.
    research : Path, optional
        The folder of dossiers, used when *ledgers* is None.

    Returns
    -------
    list of str
        ``path:line: message`` per problem; empty when every citation is ledgered.

    Raises
    ------
    ValueError
        If a guide folder or a ledger is missing or malformed, or a guide has no dossier.

    Examples
    --------
    >>> check(["no-such-guide"], [], Path("/nonexistent"))
    Traceback (most recent call last):
    ValueError: no guide folder /nonexistent/no-such-guide
    """
    shared = None if ledgers is None else ledger_urls(ledgers)
    problems: list[str] = []
    for guide in guides:
        if not (content / guide).is_dir():
            raise ValueError(f"no guide folder {content / guide}")
        if shared is None:
            own = guide_ledgers(guide, research)
            known, missing = ledger_urls(own), f"which is not in {shown(own[0])}"
        else:
            known, missing = shared, "which is in no ledger"
        files = chapter_files(content / guide)
        if not files:
            problems.append(f"{content / guide}: no chapters found")
        for path in files:
            citations, unread = cited_urls(path.read_text(encoding="utf-8"))
            found = list(unread)
            for line, where, url in citations:
                if url not in known:
                    found.append((line, f"{where} cites {url}, {missing}"))
            problems += [f"{shown(path)}:{line}: {message}" for line, message in sorted(found)]
    return problems


def main(argv: list[str] | None = None) -> int:
    """Print every unledgered or unreadable citation; return 0, 1 or 2.

    Examples
    --------
    >>> main(["--ledger", "/nonexistent.yml"])
    2
    """
    parser = argparse.ArgumentParser(description="Chapter citations must be in a ledger.")
    parser.add_argument("--guide", action="append", default=None, help="default: every guide")
    parser.add_argument("--ledger", type=Path, action="append", default=None)
    args = parser.parse_args(argv)
    try:
        guides = args.guide or sorted(
            p.name for p in CONTENT.iterdir() if p.is_dir() and p.name != "frontmatter"
        )
        problems = check(guides, args.ledger, CONTENT)
    except (ValueError, OSError, yaml.YAMLError) as exc:
        print(f"chapter-sources: {exc}", file=sys.stderr)
        return 2
    for problem in problems:
        print(problem)
    print(f"chapter-sources: {len(problems)} problem(s) in {len(guides)} guide(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
