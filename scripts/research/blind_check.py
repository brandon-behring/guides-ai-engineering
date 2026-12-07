#!/usr/bin/env python3
r"""Blind acceptance check for corrections: a finder, a checker, then a script.

Adapted from claude-books' acceptance rule Q9a. The spec
(``docs/research/existing_guides_refresh/blind_check.yml``) lists, per correction, a neutral topic
question, the old claim, the ledger URLs of its sources and the built pages that now cover the
topic. Two kinds of blind agent take part. Neither sees CORRECTIONS.md, the writers' reports,
``claims.yml`` or this spec.

1. ``find-pack`` gives a *finder* the topic questions and the built pages as text. The finder
   copies, verbatim, the passage each page now gives on each topic (``found.json``), and any
   different answer the page also gives (``other_answers``).
2. ``check-pack`` confirms that each found passage and each other answer is on its built page (or
   in its demo file), then gives a *checker* the old claims and the found passages, shuffled and
   unlabelled, with the cached source pages. The checker judges each statement and quotes the
   source passage behind each verdict (``verdicts.json``). The key that says which statement is
   old stays outside the checker's folder.
3. ``verify`` does not trust the checker's folder. Each statement must still be the entry's old
   claim or the finder's current passage and name exactly the spec's sources, each source file must
   be what ``check-pack`` writes from the cache now (compared after ``normalize``), and every entry
   needs exactly one old and one new statement. It then fails on a missing verdict, a source
   quotation that is not on one of the statement's own sources (rebuilt from the cache), an old
   claim the checker did not reject, or a found passage it did not judge ``supported``. A finder's
   or a checker's quotation needs at least ``MIN_QUOTE_WORDS`` words. A verdict of
   ``partly supported``, and any other answer the finder found, passes only if ``--adjudication``
   gives the reason; the report lists every acceptance it used and every adjudication of the run it
   did not use. For a found passage (``kind: new``, the default) the reason says why the part no
   source states is the chapter's own reasoning. For an old claim (``kind: old``) it says which
   overreach the checker named: a scope correction makes the old claim wider than its source, which
   a careful checker calls partly supported rather than false. For an other answer (``kind: other``)
   it says why the second answer does not restate the old claim. A ``supported`` old claim can never
   be accepted.

Limits. The blindness of finders and checkers holds by instruction: the keys and ``found.json``
sit under ``--out``, outside the checker's folder but reachable from it. An old claim and its
found passage share a ``Sources`` line, so a checker can pair them. Old claims are hand-typed spec
text while found passages are page text, and the difference in form can show which is which.
Nothing mechanical checks that a found passage answers its topic: any passage on the page passes,
and the checker is not shown the topic question, so it judges whether a statement is true, not
whether it answers the topic (showing it would change the protocol of the recorded rounds). A
source that ships its content in scripts (see ``source_text``) is quoted from all of its script
text, so a string a reader never sees, such as configuration, can count as a source passage.

Usage::

    python3 scripts/research/blind_check.py find-pack  --out DIR [--force]
    python3 scripts/research/blind_check.py check-pack --out DIR [--force]
    python3 scripts/research/blind_check.py verify     --out DIR [--adjudication FILE]

``--entries B03,B04`` limits any command to those spec entries (a second round). ``find-pack``
deletes the whole ``DIR/find`` tree and ``check-pack`` the whole ``DIR/check`` and ``DIR/keys``
trees, so no batch of an earlier round survives; each refuses while its tree holds agent output
(``found.json``, ``verdicts.json``) unless ``--force`` is given. A packet is built in a staging
folder under ``DIR`` and swapped in only when complete, so a failed build leaves the old one whole.
An adjudication row binds to the statement it accepts through ``statement_sha256``
(``statement_hash``); ``verify`` prints the hash it found when the row lacks it or differs.

Exit 0 when every check passes, 1 when one fails, 2 on unreadable input.
"""

from __future__ import annotations

import argparse
import contextlib
import functools
import hashlib
import html
import json
import random
import re
import shutil
import sys
import tempfile
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import NamedTuple

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from find_excerpt import cached_text  # noqa: E402

FOLDER = Path("docs/research/existing_guides_refresh")
SPEC = FOLDER / "blind_check.yml"
MANIFEST = FOLDER / "cache_manifest.yml"
DIST = Path("dist")
DEMOS = Path("src/data")
SEED = 20261207
MIN_QUOTE_WORDS = 6
VERDICTS = ("supported", "partly supported", "not supported", "contradicted")
REJECT = {"not supported", "contradicted"}
KINDS = ("new", "old", "other")
SOURCE_ID = re.compile(r"S\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
BLOCK_TAGS = (
    "p|div|li|ul|ol|h[1-6]|tr|td|th|table|section|article|aside|header|footer|nav|br|summary"
    "|details|blockquote|pre|figure|figcaption|dt|dd"
)
BLOCK = re.compile(rf"</?({BLOCK_TAGS})\b[^>]*>", re.I)
HIDDEN = re.compile(r"<(script|style|template|noscript|svg)\b(?:[^>]*/>|.*?</\1>)", re.S | re.I)
STYLING = re.compile(r"<(style|svg)\b(?:[^>]*/>|.*?</\1>)", re.S | re.I)
SCRIPT = re.compile(r"<script\b[^>]*>(.*?)</script>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")
ATTRIBUTE = r"""\s+[\w:.-]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'<>=`]+))?"""
SHAPED_TAG = re.compile(rf"</?[A-Za-z][\w:-]*(?:{ATTRIBUTE})*\s*/?>")
HTML_DOC = re.compile(
    r"\A\ufeff?\s*(?:<\?xml[^>]*\?>\s*)?(?:<!--.*?-->\s*)*<(?:!doctype\s+html|html\b)", re.S | re.I
)
MATHML = re.compile(r'<span class="katex-mathml">.*?</span>', re.S)
UNIFY = str.maketrans(
    {
        0x201C: '"',
        0x201D: '"',
        0x2018: "'",
        0x2019: "'",
        0xA0: " ",
        0x2009: " ",
        0x202F: " ",
        0x2011: "-",
        0x2013: "-",
        0x2014: "-",
        0x2026: "...",
        0xAD: None,
        0x200B: None,
        0xFEFF: None,
    }
)
FINDER_BRIEF = """# Blind check: topics

Read only the files in this folder. For each topic below, read its page files (and demo files, if
listed) and copy, verbatim, the passage that answers the topic question as the pages now answer it:
one sentence, or two or three consecutive sentences when one does not carry the answer. Copy the
text exactly as it appears in the file.

If a page also gives a different answer somewhere else, copy that passage too, into
`other_answers`.

Write `found.json` in this folder: a JSON list with one object per topic, with the keys `id`,
`page` (the page id or the demo id, exactly as listed), `quote`, `other_answers` (a list, usually
empty) and `note`.
"""
CHECKER_BRIEF = """# Blind check: statements

Read only the files in this folder. Each statement below names the source files to judge it
against. Some statements are true and some are false; judge each on its own. For each statement:

1. Give a verdict about the present, against those sources only: `supported`, `partly supported`,
   `not supported` (the sources do not say it) or `contradicted` (the sources say otherwise).
2. Quote, verbatim, the one passage of a source file that most decides the verdict, and name the
   file. Copy it exactly as it appears in the file. Do not join passages that are apart in the file.

Write `verdicts.json` in this folder: a JSON list with one object per statement, with the keys
`id`, `verdict`, `source` (for example `S1`), `quote` and `reason`.
"""

Problem = tuple[str, str]


class Outcome(NamedTuple):
    """What ``verify`` found: problems as (entry id, message), and the adjudications it used.

    Examples
    --------
    >>> Outcome([("B1", "B1: no verdict")], set()).problems
    [('B1', 'B1: no verdict')]
    """

    problems: list[Problem]
    used: set[tuple[str, str]]


class Ruling(NamedTuple):
    """One adjudication: why a statement is accepted, and the sha256 of the statement it accepts.

    Examples
    --------
    >>> Ruling("the chapter's own arithmetic", None).reason
    "the chapter's own arithmetic"
    """

    reason: str
    sha256: str | None


def is_text_list(value: object) -> bool:
    """Return True when *value* is a list of non-empty strings.

    Examples
    --------
    >>> is_text_list(["a", "b"]), is_text_list("ab"), is_text_list(["a", ""]), is_text_list([])
    (True, False, False, True)
    """
    return isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)


def entry_problem(entry: dict) -> str | None:
    """Return why a spec entry's values have the wrong type, or None when they are sound.

    ``id``, ``topic`` and ``old_claim`` are non-empty strings; ``sources`` and ``pages`` are
    non-empty lists of strings, every source an https URL; ``demos``, if present, a list of strings.
    Pages and demos are relative paths that stay inside their folder (no ``..``).

    Examples
    --------
    >>> base = {"id": "B1", "topic": "t", "old_claim": "o", "pages": ["g/s"]}
    >>> entry_problem({**base, "sources": ["https://e.x/"]}) is None
    True
    >>> entry_problem({**base, "sources": "https://e.x/"})
    "has sources 'https://e.x/'; expected a non-empty list of strings"
    >>> entry_problem({**base, "sources": ["http://e.x/"]})
    "has sources that are not https URLs: ['http://e.x/']"
    >>> entry_problem({**base, "sources": ["https://e.x/"], "demos": ["../secret.json"]})
    "has demos that leave their folder: ['../secret.json']"
    """
    for name in ("id", "topic", "old_claim"):
        if not isinstance(entry[name], str) or not entry[name].strip():
            return f"has {name} {entry[name]!r}; expected a non-empty string"
    for name in ("sources", "pages"):
        if not entry[name] or not is_text_list(entry[name]):
            return f"has {name} {entry[name]!r}; expected a non-empty list of strings"
    insecure = [url for url in entry["sources"] if not url.startswith("https://")]
    if insecure:
        return f"has sources that are not https URLs: {insecure}"
    if "demos" in entry and not is_text_list(entry["demos"]):
        return f"has demos {entry['demos']!r}; expected a list of strings"
    for name in ("pages", "demos"):
        paths = [Path(p) for p in entry.get(name) or []]
        outside = [str(p) for p in paths if p.is_absolute() or ".." in p.parts]
        if outside:
            return f"has {name} that leave their folder: {outside}"
    return None


def yaml_entries(path: Path) -> list:
    r"""Return the ``entries`` list of a YAML file; raise ValueError on a file of another shape.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     f = Path(tmp) / "a.yml"
    ...     _ = f.write_text("- id: B1\n")
    ...     yaml_entries(f)  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: .../a.yml: expected a mapping with an entries list, found list
    """
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    entries = doc.get("entries") if isinstance(doc, dict) else None
    if not isinstance(doc, dict) or not isinstance(entries, (list, type(None))):
        found = type(doc if not isinstance(doc, dict) else entries).__name__
        raise ValueError(f"{path}: expected a mapping with an entries list, found {found}")
    return entries or []


def load_spec(path: Path) -> list[dict]:
    r"""Return the spec's entries; raise ValueError on a missing key, a bad type or a duplicate id.

    Examples
    --------
    >>> import tempfile
    >>> spec = "entries:\n- {id: B1, topic: t, old_claim: o, sources: ['https://e.x'], pages: [g]}"
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     f = Path(tmp) / "s.yml"
    ...     _ = f.write_text(spec)
    ...     [e["id"] for e in load_spec(f)]
    ['B1']
    """
    entries = yaml_entries(path)
    if not entries:
        raise ValueError(f"{path}: no entries")
    seen: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError(f"{path}: an entry is a {type(entry).__name__}, not a mapping")
        missing = {"id", "topic", "old_claim", "sources", "pages"} - set(entry)
        if missing:
            raise ValueError(f"{path}: entry {entry.get('id')!r} lacks {sorted(missing)}")
        problem = entry_problem(entry)
        if problem:
            raise ValueError(f"{path}: entry {entry['id']!r} {problem}")
        if entry["id"] in seen:
            raise ValueError(f"{path}: duplicate id {entry['id']}")
        seen.add(entry["id"])
    return entries


def select_entries(entries: list[dict], names: str | None) -> list[dict]:
    """Return the entries that ``--entries`` names, all of them when it is None.

    Raise ValueError when *names* names no id or an id the spec lacks.

    Examples
    --------
    >>> [e["id"] for e in select_entries([{"id": "B1"}, {"id": "B2"}], " B2, ")]
    ['B2']
    >>> select_entries([{"id": "B1"}], ",")
    Traceback (most recent call last):
    ValueError: --entries ',' names no id
    """
    if names is None:
        return entries
    wanted = [name.strip() for name in names.split(",") if name.strip()]
    if not wanted:
        raise ValueError(f"--entries {names!r} names no id")
    unknown = sorted(set(wanted) - {e["id"] for e in entries})
    if unknown:
        raise ValueError(f"--entries names ids not in the spec: {unknown}")
    return [e for e in entries if e["id"] in wanted]


def html_text(raw: str, main_only: bool = True, keep_scripts: bool = False) -> str:
    r"""Return the readable text of an HTML page, one block per line.

    Scripts, styles, SVG and KaTeX's MathML copy are dropped, and line breaks inside a block
    become spaces. A self-closing ``<svg/>`` is dropped alone, not up to the next ``</svg>``. With
    *main_only*, only the ``<main>`` element is kept when there is one. With *keep_scripts*, the
    text inside scripts is kept (see ``strip_tags``), for pages that ship their content there.

    Examples
    --------
    >>> html_text("<nav>Menu</nav><main><p>A <b>bold</b>\n  claim.</p><script>x=1</script>"
    ...           "<p>Next</p></main>")
    'A bold claim.\nNext'
    >>> html_text("<main><p>A</p><svg viewBox='0 0 1 1'/><p>B</p><svg><path/></svg></main>")
    'A\nB'
    """
    body = MATHML.sub(" ", (STYLING if keep_scripts else HIDDEN).sub(" ", raw))
    main = re.search(r"<main\b.*?</main>", body, re.S | re.I) if main_only else None
    body = BLOCK.sub("\n", re.sub(r"\s+", " ", main.group(0) if main else body))
    body = html.unescape(strip_tags(body, keep_scripts)).translate(UNIFY)
    lines = (re.sub(r"[ \t]+", " ", line).strip() for line in body.splitlines())
    return "\n".join(line for line in lines if line)


def strip_tags(body: str, keep_scripts: bool = False) -> str:
    """Delete the tags of *body*; with *keep_scripts*, keep the text inside its scripts.

    Outside a script every ``<...>`` span is a tag or a comment, because page text escapes ``<``.
    Inside a script ``<`` is often an operator, so only spans shaped like a tag (``<p>``,
    ``</a>``, ``<br/>``, ``<a href="x">``) are deleted there, and ``i<n && m>0`` survives.

    Examples
    --------
    >>> strip_tags("<p>Hi</p> <script>if (i<n && m>0) s = '<b>bold</b>'</script>", True)
    "Hi if (i<n && m>0) s = 'bold'"
    >>> strip_tags("<p>Hi</p> <script>if (i<n && m>0) s = 1</script>")
    'Hi if (i0) s = 1'
    """
    if not keep_scripts:
        return TAG.sub("", body)
    # SCRIPT has one group, so the pieces alternate: outside text, script text, outside text, ...
    pieces = SCRIPT.split(body)
    return "".join(SHAPED_TAG.sub("", p) if i % 2 else TAG.sub("", p) for i, p in enumerate(pieces))


def display(text: str) -> str:
    r"""Return *text* as a checker sees it: ``UNIFY`` applied, ``\$`` unescaped, single spaces.

    Unlike ``normalize`` it deletes no ``*`` or backtick, which can carry meaning (``2*5``,
    ``*.py``, inline code). ``normalize`` of the result equals ``normalize`` of *text*, so a packed
    statement still compares with its source text.

    Examples
    --------
    >>> display("Cost is  O(n*d)\n for `*.py` files" + chr(0x2014) + "all \\$5")
    'Cost is O(n*d) for `*.py` files-all $5'
    """
    return re.sub(r"\s+", " ", text.translate(UNIFY).replace("\\$", "$")).strip()


def normalize(text: str) -> str:
    r"""Return *text* for matching: straight quotes, no Markdown emphasis, one space per run.

    ``UNIFY`` also folds en and em dashes and the non-breaking hyphen to ``-``, the ellipsis to
    ``...``, and deletes soft hyphens, zero-width spaces and byte-order marks. Both sides of every
    comparison go through this function.

    Examples
    --------
    >>> normalize(chr(0x201C) + "It" + chr(0x2019) + "s  **here**," + chr(0x201D) + "\n said")
    '"It\'s here," said'
    >>> normalize("a" + chr(0x2013) + "b " + chr(0x2014) + " c" + chr(0x2026) + " so" + chr(0xAD)
    ...           + "ft" + chr(0x200B) + " non" + chr(0x2011) + "stop" + chr(0xFEFF))
    'a-b - c... soft non-stop'
    """
    text = text.translate(UNIFY).replace("\\$", "$")
    text = re.sub(r"[*`]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def contains(text: str, quote: str) -> bool:
    """Return True when *quote* occurs in *text* and neither starts nor ends inside a word.

    Both arguments are already normalized. A quote that begins (or ends) with a letter or digit
    must not have one right before (or after) it, so ``5% passed`` does not match ``95% passed``.

    Examples
    --------
    >>> contains("so 95% passed.", "5% passed."), contains("so 5% passed.", "5% passed.")
    (False, True)
    >>> contains("the widgets-only list", "widgets"), contains("gadgetry", "gadget")
    (True, False)
    """
    head = r"(?<!\w)" if re.match(r"\w", quote) else ""
    tail = r"(?!\w)" if re.search(r"\w\Z", quote) else ""
    return re.search(head + re.escape(quote) + tail, text) is not None


def inside(root: Path, relative: str) -> Path:
    """Return ``root / relative``; raise ValueError when it resolves outside *root*.

    A ``..`` part or a symbolic link can lead a spec path out of ``dist`` or ``src/data``.

    Examples
    --------
    >>> inside(Path("/srv/data"), "quiz/d.json")
    PosixPath('/srv/data/quiz/d.json')
    >>> inside(Path("/srv/data"), "../etc/passwd")
    Traceback (most recent call last):
    ValueError: ../etc/passwd resolves outside /srv/data
    """
    path = root / relative
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"{relative} resolves outside {root}")
    return path


def built_page(dist: Path, page: str) -> Path:
    """Return the built HTML of ``guide/slug``; raise ValueError if it was not built.

    Examples
    --------
    >>> built_page(Path("/nonexistent"), "g/s")  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: no built page for g/s at ...; run npm run build (a draft chapter, ...)
    """
    path = inside(dist, f"chapters/{page}/index.html")
    if not path.is_file():
        raise ValueError(
            f"no built page for {page} at {path}; run npm run build (a draft chapter, one with"
            " draft: true, has no built page, so it cannot be blind-checked)"
        )
    return path


def demo_strings(path: Path) -> list[str]:
    """Return the strings of a demo JSON file that a reader is told are true, depth first.

    A quiz item's ``candidates`` are skipped, since a wrong candidate may state a misconception;
    its ``correct`` answer is kept (a string, or an index into ``candidates``). Every other
    string counts: prompts, explanations, principles, notes.

    Examples
    --------
    >>> import tempfile
    >>> item = {"prompt": "p", "candidates": ["right", "wrong"], "correct": "right"}
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     f = Path(tmp) / "d.json"
    ...     _ = f.write_text(json.dumps({"note": "n", "items": [item, {"x": [3, "y"]}]}))
    ...     demo_strings(f)
    ['n', 'p', 'right', 'y']
    """
    out: list[str] = []
    stack: list[object] = [json.loads(path.read_text(encoding="utf-8"))]
    while stack:
        node = stack.pop()
        if isinstance(node, str):
            out.append(node)
        elif isinstance(node, dict):
            stack.extend(reversed([quiz_value(node, k) for k in node if k != "candidates"]))
        elif isinstance(node, list):
            stack.extend(reversed(node))
    return out


def quiz_value(node: dict, key: str) -> object:
    """Return ``node[key]``, with an index ``correct`` replaced by the candidate it names.

    Examples
    --------
    >>> quiz_value({"candidates": ["a", "b"], "correct": 1}, "correct")
    'b'
    >>> quiz_value({"candidates": ["a"], "correct": 7}, "correct") is None
    True
    """
    value, candidates = node[key], node.get("candidates")
    index = isinstance(value, int) and not isinstance(value, bool)
    if key == "correct" and index and isinstance(candidates, list):
        return candidates[value] if 0 <= value < len(candidates) else None
    return value


def page_file(page: str) -> str:
    """Return the packet file name of a built page id.

    Examples
    --------
    >>> page_file("evaluation/llm-as-judge")
    'evaluation__llm-as-judge.txt'
    """
    return page.replace("/", "__") + ".txt"


def passage_problem(entry: dict, text: str, where: str, dist: Path, demos: Path) -> str | None:
    """Return why a finder's passage fails, as a predicate, or None when it is on *where*.

    The passage needs at least ``MIN_QUOTE_WORDS`` words, and *where* must be one of the entry's
    pages (checked against the built page) or demos (checked against ``demo_strings``). The match
    must not start or end inside a word (``contains``).

    Examples
    --------
    >>> passage_problem({"pages": ["g/s"]}, "Too short a passage.", "g/s", Path("."), Path("."))
    'has 4 word(s); at least 6 are needed'
    >>> passage_problem({"pages": ["g/s"]}, "1 2 3 4 5 6", "x", Path("."), Path("."))
    "names 'x', which is not one of the entry's pages or demos"
    """
    quote = normalize(text)
    if not quote:
        return "is empty"
    words = len(quote.split())
    if words < MIN_QUOTE_WORDS:
        return f"has {words} word(s); at least {MIN_QUOTE_WORDS} are needed"
    if where in entry["pages"]:
        page = html_text(built_page(dist, where).read_text(encoding="utf-8"))
        return None if contains(normalize(page), quote) else f"is not on {where}"
    if where in (entry.get("demos") or []):
        found = any(contains(normalize(s), quote) for s in demo_strings(inside(demos, where)))
        return None if found else f"is not in {where}"
    return f"names {where!r}, which is not one of the entry's pages or demos"


def quote_problem(entry: dict, row: dict | None, dist: Path, demos: Path) -> Problem | None:
    """Return (entry id, why) a finder's row fails, or None when its quote is on its page or demo.

    Examples
    --------
    >>> quote_problem({"id": "B1", "pages": ["g/s"]}, None, Path("."), Path("."))
    ('B1', 'B1: the finder returned no passage')
    >>> quote_problem({"id": "B1", "pages": ["g/s"]}, {"quote": None}, Path("."), Path("."))
    ('B1', "B1: the finder's row has no quote (found None)")
    """
    eid = entry["id"]
    if row is None:
        return eid, f"{eid}: the finder returned no passage"
    quote, where = row.get("quote"), row.get("page")
    for name, value in (("quote", quote), ("page", where)):
        if not isinstance(value, str):
            return eid, f"{eid}: the finder's row has no {name} (found {value!r})"
    why = passage_problem(entry, quote, where, dist, demos)
    return (eid, f"{eid}: the passage {why}") if why else None


def other_answers(row: dict | None) -> list[str]:
    """Return a finder's other answers; raise ValueError when they are not a list of strings.

    Examples
    --------
    >>> other_answers({"id": "B1", "other_answers": ["A second answer."]})
    ['A second answer.']
    >>> other_answers(None), other_answers({"id": "B1"})
    ([], [])
    >>> other_answers({"id": "B1", "other_answers": "text"})
    Traceback (most recent call last):
    ValueError: B1: other_answers is 'text'; expected a list of strings
    """
    others = (row or {}).get("other_answers") or []
    if not is_text_list(others):
        raise ValueError(
            f"{row.get('id')}: other_answers is {others!r}; expected a list of strings"
        )
    return others


def placement_problems(entry: dict, row: dict | None, dist: Path, demos: Path) -> list[Problem]:
    """Return (entry id, why) for a finder's quote, and each other answer, not on its page or demo.

    Examples
    --------
    >>> row = {"id": "B1", "page": "x", "quote": "", "other_answers": ["1 2 3 4 5 6"]}
    >>> for _, why in placement_problems({"id": "B1", "pages": []}, row, Path("."), Path(".")):
    ...     print(why)
    B1: the passage is empty
    B1: an other answer names 'x', which is not one of the entry's pages or demos: 1 2 3 4 5 6
    """
    eid, page = entry["id"], (row or {}).get("page")
    where = page if isinstance(page, str) else ""
    quote = quote_problem(entry, row, dist, demos)
    return ([quote] if quote else []) + [
        (eid, f"{eid}: an other answer {why}: {other}")
        for other in other_answers(row)
        if (why := passage_problem(entry, other, where, dist, demos))
    ]


def old_claim_problems(entry: dict, dist: Path, demos: Path) -> list[Problem]:
    """Return (entry id, why) for each listed page or demo that still carries the old claim.

    Every listed page is read, so one that is no longer built raises ValueError, and a correction
    listed on several pages cannot pass on one while another still states the old claim.

    Examples
    --------
    >>> import tempfile
    >>> entry = {"id": "B1", "old_claim": "Widgets were retired.", "pages": ["g/s"]}
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     (Path(tmp) / "chapters" / "g" / "s").mkdir(parents=True)
    ...     page = Path(tmp) / "chapters" / "g" / "s" / "index.html"
    ...     _ = page.write_text("<main><p>Widgets were retired.</p></main>")
    ...     old_claim_problems(entry, Path(tmp), Path(tmp))
    [('B1', 'B1: the old claim is still on g/s')]
    """
    eid, claim = entry["id"], normalize(entry["old_claim"])
    problems: list[Problem] = []
    for page in entry["pages"]:
        text = normalize(html_text(built_page(dist, page).read_text(encoding="utf-8")))
        if contains(text, claim):
            problems.append((eid, f"{eid}: the old claim is still on {page}"))
    for demo in entry.get("demos") or []:
        if any(contains(normalize(s), claim) for s in demo_strings(inside(demos, demo))):
            problems.append((eid, f"{eid}: the old claim is still in {demo}"))
    return problems


def load_rows(out: Path, pattern: str) -> dict[str, dict]:
    """Return the rows of every JSON list matching *pattern* under *out*, keyed by ``id``.

    Raise ValueError on a file that is not a list, a row that is not an object or has no ``id``,
    and an id that appears twice, in one file or across the files.

    Examples
    --------
    >>> load_rows(Path("/nonexistent"), "*/found.json")
    {}
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     _ = (Path(tmp) / "v.json").write_text('[{"id": "T01"}, {"id": "T01"}]')
    ...     load_rows(Path(tmp), "v.json")  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: .../v.json: duplicate id 'T01' (first in .../v.json)
    """
    rows: dict[str, dict] = {}
    origin: dict[str, Path] = {}
    for path in sorted(out.glob(pattern)):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError(f"{path}: expected a JSON list, found {type(data).__name__}")
        for row in data:
            if not isinstance(row, dict):
                raise ValueError(f"{path}: expected an object per row, found {type(row).__name__}")
            rid = row.get("id")
            if not isinstance(rid, str) or not rid:
                raise ValueError(f"{path}: a row has no string id: {rid!r}")
            if rid in rows:
                raise ValueError(f"{path}: duplicate id {rid!r} (first in {origin[rid]})")
            rows[rid], origin[rid] = row, path
    return rows


def guard_trees(trees: list[Path], agent_output: str, force: bool) -> None:
    """Raise ValueError when a tree in *trees* holds agent output and *force* is not given.

    Agent output is any file named *agent_output*. The error names the trees that would be
    deleted and the agent output in them. Nothing is deleted here.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     tree = Path(tmp) / "find"
    ...     (tree / "batch-1").mkdir(parents=True)
    ...     _ = (tree / "batch-1" / "found.json").write_text("[]")
    ...     guard_trees([tree], "found.json", force=True)
    ...     guard_trees([tree], "found.json", force=False)  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: ...find holds agent output (...found.json); ...pass --force to delete it
    """
    held = {tree: sorted(tree.rglob(agent_output)) for tree in trees if tree.is_dir()}
    blocked = {tree: files for tree, files in held.items() if files}
    if blocked and not force:
        detail = "; ".join(
            f"{tree} holds agent output ({', '.join(map(str, files))})"
            for tree, files in blocked.items()
        )
        doomed = ", ".join(str(tree) for tree in held)
        raise ValueError(
            f"{detail}; this command deletes the whole of {doomed}; pass --force to delete it"
        )


@contextlib.contextmanager
def staging(out: Path) -> Iterator[Path]:
    """Yield a new folder under *out* to build a packet in; delete what is left of it on exit.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     with staging(Path(tmp)) as root:
    ...         root.name.startswith(".staging-")
    ...     list(Path(tmp).iterdir())
    True
    []
    """
    out.mkdir(parents=True, exist_ok=True)
    root = Path(tempfile.mkdtemp(prefix=".staging-", dir=out))
    try:
        yield root
    finally:
        shutil.rmtree(root, ignore_errors=True)


def swap_in(root: Path, out: Path, names: tuple[str, ...], agent_output: str) -> None:
    """Replace each ``out/<name>`` by the finished ``root/<name>``; print deleted agent output.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     out, root = Path(tmp) / "out", Path(tmp) / "root"
    ...     (out / "find" / "batch-9").mkdir(parents=True)
    ...     (root / "find" / "batch-1").mkdir(parents=True)
    ...     swap_in(root, out, ("find",), "found.json")
    ...     [p.name for p in (out / "find").iterdir()]
    ['batch-1']
    """
    for name in names:
        tree = out / name
        if tree.exists():
            outputs = sorted(tree.rglob(agent_output))
            if outputs:
                count = sum(1 for p in tree.rglob("*") if p.is_file())
                print(f"blind-check: --force: deleting {tree} ({count} file(s)),", end=" ")
                print(f"including agent output {', '.join(map(str, outputs))}")
            shutil.rmtree(tree)
        (root / name).rename(tree)


def find_pack(
    entries: list[dict], out: Path, size: int, dist: Path, demos: Path, force: bool = False
) -> list[Path]:
    """Write the finders' folders, replacing the whole ``out/find`` tree; return them.

    Each holds ``questions.md`` (ids, topic questions and file names only), the built pages as
    text and the demo files. No old claim, source or correction is written. The tree is built in
    ``staging`` and swapped in only when every page and demo has been read.

    Examples
    --------
    >>> find_pack([], Path("/nonexistent"), 0, Path("."), Path("."))  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: batch size must be >= 1, got 0
    """
    if size < 1:
        raise ValueError(f"batch size must be >= 1, got {size}")
    guard_trees([out / "find"], "found.json", force)
    with staging(out) as root:
        names = write_find_batches(entries, root / "find", size, dist, demos)
        swap_in(root, out, ("find",), "found.json")
    return [out / "find" / name for name in names]


def write_find_batches(
    entries: list[dict], tree: Path, size: int, dist: Path, demos: Path
) -> list[str]:
    """Write the finders' batch folders under *tree*; return their names.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     write_find_batches([], Path(tmp) / "find", 9, Path("."), Path("."))
    []
    """
    tree.mkdir(parents=True)
    names = []
    for n, start in enumerate(range(0, len(entries), size), 1):
        batch = entries[start : start + size]
        folder = tree / f"batch-{n}"
        for sub in ("pages", "demos"):
            (folder / sub).mkdir(parents=True)
        lines = [FINDER_BRIEF]
        for entry in batch:
            pages = ", ".join(f"`pages/{page_file(p)}` (page id `{p}`)" for p in entry["pages"])
            lines += [
                f"## {entry['id']}",
                f"- Topic question: {entry['topic']}",
                f"- Pages: {pages}",
            ]
            for page in entry["pages"]:
                raw = built_page(dist, page).read_text(encoding="utf-8")
                text = html_text(raw) + "\n"
                (folder / "pages" / page_file(page)).write_text(text, encoding="utf-8")
            for demo in entry.get("demos") or []:
                (folder / "demos" / demo).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(inside(demos, demo), folder / "demos" / demo)
            if entry.get("demos"):
                listed = ", ".join(f"`demos/{d}` (demo id `{d}`)" for d in entry["demos"])
                lines.append(f"- Demo files: {listed}")
            lines.append("")
        (folder / "questions.md").write_text("\n".join(lines), encoding="utf-8")
        names.append(folder.name)
    return names


def source_text(url: str, manifests: list[Path]) -> str:
    """Return a cached source as text: HTML is reduced to its visible text, other text is kept.

    A cached file is HTML when it starts with a doctype or an ``<html>`` tag (after an optional
    byte-order mark, XML declaration or comments); Markdown or text that only mentions ``<div>``
    is kept whole, comments included. A page whose visible text is under 2,000 characters and
    under 5% of the page ships its content in a script (as some documentation sites do), so the
    script text is kept.

    Examples
    --------
    >>> source_text("https://nowhere.invalid/", [])  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    text = cached_text(url, manifests)
    if not HTML_DOC.match(text):
        return text
    visible = html_text(text, main_only=False)
    if len(visible) < 2000 and len(visible) < 0.05 * len(text):
        return html_text(text, main_only=False, keep_scripts=True)
    return visible


def source_file(url: str, manifests: list[Path]) -> str:
    """Return what ``check-pack`` writes to a checker's ``sources/S<n>.txt`` for *url*.

    Examples
    --------
    >>> source_file("https://nowhere.invalid/", [])  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    return f"URL: {url}\n\n{source_text(url, manifests)}\n"


def batch_seed(n: int, texts: list[str]) -> str:
    """Return the shuffle seed of checker batch *n*: SEED, *n* and a sha256 of its statements.

    The seed is deterministic, but two batches of the same number shuffle differently unless their
    statements are the same.

    Examples
    --------
    >>> batch_seed(1, ["a", "b"]) == batch_seed(1, ["a", "b"]) != batch_seed(1, ["a", "c"])
    True
    >>> batch_seed(2, ["a"])[:11]
    '20261207-2-'
    """
    digest = hashlib.sha256("\n".join(texts).encode("utf-8")).hexdigest()
    return f"{SEED}-{n}-{digest}"


def check_pack(
    entries: list[dict],
    found: dict[str, dict],
    out: Path,
    size: int,
    manifests: list[Path],
    force: bool = False,
) -> list[Path]:
    """Write the checkers' folders under ``out/check`` and their keys under ``out/keys``.

    Both trees are replaced whole, built in ``staging`` and swapped in only when every source has
    been read. Entries are sorted by their first source, so a batch shares source pages. Each
    entry gives two statements, its old claim and the finder's passage (as ``display`` gives
    them), shuffled under neutral ids with a seed from ``batch_seed``. Only the key, outside the
    checker's folder, says which is which.

    Examples
    --------
    >>> check_pack([], {}, Path("/nonexistent"), 0, [])  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: batch size must be >= 1, got 0
    """
    if size < 1:
        raise ValueError(f"batch size must be >= 1, got {size}")
    ordered = sorted(entries, key=lambda e: (e["sources"][0], e["id"]))
    guard_trees([out / "check", out / "keys"], "verdicts.json", force)
    with staging(out) as root:
        names = write_check_batches(ordered, found, root, size, manifests)
        swap_in(root, out, ("check", "keys"), "verdicts.json")
    return [out / "check" / name for name in names]


def write_check_batches(
    ordered: list[dict], found: dict[str, dict], root: Path, size: int, manifests: list[Path]
) -> list[str]:
    """Write the checkers' folders under ``root/check`` and keys under ``root/keys``; return names.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     names = write_check_batches([], {}, Path(tmp), 9, [])
    ...     names, sorted(p.name for p in Path(tmp).iterdir())
    ([], ['check', 'keys'])
    """
    for tree in ("check", "keys"):
        (root / tree).mkdir(parents=True)
    names = []
    for n, start in enumerate(range(0, len(ordered), size), 1):
        batch = ordered[start : start + size]
        folder = root / "check" / f"batch-{n}"
        (folder / "sources").mkdir(parents=True)
        urls = list(dict.fromkeys(u for e in batch for u in e["sources"]))
        sid = {u: f"S{i}" for i, u in enumerate(urls, 1)}
        for url, name in sid.items():
            text = source_file(url, manifests)
            (folder / "sources" / f"{name}.txt").write_text(text, encoding="utf-8")
        statements = [
            (e, kind, display(text))
            for e in batch
            for kind, text in (("old", e["old_claim"]), ("new", found[e["id"]]["quote"]))
        ]
        random.Random(batch_seed(n, [text for _, _, text in statements])).shuffle(statements)
        key, lines = {}, [CHECKER_BRIEF]
        for i, (entry, kind, text) in enumerate(statements, 1):
            tid = f"T{i:02d}"
            key[tid] = {"entry": entry["id"], "kind": kind}
            files = ", ".join(f"`sources/{sid[u]}.txt`" for u in entry["sources"])
            lines += [f"## {tid}", "", f"> {text}", "", f"- Sources: {files}", ""]
        (folder / "statements.md").write_text("\n".join(lines), encoding="utf-8")
        key_text = json.dumps(key, indent=1) + "\n"
        (root / "keys" / f"batch-{n}.json").write_text(key_text, encoding="utf-8")
        names.append(folder.name)
    return names


def parse_statements(text: str) -> dict[str, tuple[str, list[str]]]:
    r"""Return each statement of a checker's ``statements.md``: id -> (packed text, source ids).

    The text is the block's first ``> `` line and the source ids come from its first
    ``- Sources:`` line. A Sources item not of the form ```sources/<id>.txt``` is returned whole,
    so the caller rejects it. Raise ValueError on a statement id that appears twice.

    Examples
    --------
    >>> parse_statements("# Brief\n\n## T01\n\n> A claim.\n\n- Sources: `sources/S1.txt`, `x`\n")
    {'T01': ('A claim.', ['S1', '`x`'])}
    """
    out: dict[str, tuple[str, list[str]]] = {}
    tid: str | None = None
    for line in text.splitlines():
        head = re.fullmatch(r"## (T\d+)", line.strip())
        if head:
            tid = head.group(1)
            if tid in out:
                raise ValueError(f"statements.md: statement {tid} appears twice")
            out[tid] = ("", [])
        elif tid and line.startswith("> ") and not out[tid][0]:
            out[tid] = (line[2:], out[tid][1])
        elif tid and line.startswith("- Sources:") and not out[tid][1]:
            items = [item.strip() for item in line.split(":", 1)[1].split(",") if item.strip()]
            matches = [re.fullmatch(r"`sources/(.*)\.txt`", item) for item in items]
            ids = [m.group(1) if m else item for m, item in zip(matches, items)]
            out[tid] = (out[tid][0], ids)
    return out


def statement_sources(
    folder: Path, sids: list[str], entry: dict, rebuild: Callable[[str], str]
) -> tuple[dict[str, str], str | None]:
    """Return a statement's sources rebuilt from the cache, and why its packed copies fail.

    *rebuild* maps a URL to ``normalize(source_text(url, manifests))``. The first value maps each
    source id to that text, the source without its ``URL:`` header, so a quote cannot lean on the
    header; it is empty when the second value, the reason, is not None. Each id must have the form
    ``S<n>``, its file must open with a ``URL:`` line and a blank line, the URLs must be the
    entry's spec sources, and each file must be what ``check-pack`` writes for its URL from the
    cache now. Bodies are compared after ``normalize``, so a packet written before ``UNIFY`` last
    grew still verifies.

    Examples
    --------
    >>> statement_sources(Path("."), ["../x"], {"sources": ["https://e.x/"]}, str)
    ({}, "the statement names ['../x'], which are not source ids")
    """
    if not sids:
        return {}, "the statement names no source"
    bad = [s for s in sids if not SOURCE_ID.fullmatch(s)]
    if bad:
        return {}, f"the statement names {bad}, which are not source ids"
    files = {s: folder / "sources" / f"{s}.txt" for s in sids}
    missing = [f"{s}.txt" for s, path in files.items() if not path.is_file()]
    if missing:
        return {}, f"no source file {missing}"
    packed = {s: path.read_text(encoding="utf-8") for s, path in files.items()}
    heads = {s: re.match(r"URL: (\S+)\n\n", text) for s, text in packed.items()}
    urls = {s: m.group(1) if m else "" for s, m in heads.items()}
    if set(urls.values()) != set(entry["sources"]):
        named, spec = sorted(urls.values()), sorted(entry["sources"])
        return {}, f"the statement's sources {named} are not the spec's {spec}"
    texts: dict[str, str] = {}
    for s, url in urls.items():
        rebuilt = rebuild(url)
        body = packed[s][m.end() :] if (m := heads[s]) else packed[s]
        if normalize(body) != rebuilt:
            return {}, f"sources/{s}.txt is not what the cache holds for {url}"
        texts[s] = rebuilt
    return texts, None


def statement_hash(text: str) -> str:
    """Return the sha256 an adjudication's ``statement_sha256`` must hold: of ``normalize(text)``.

    For ``kind: other`` the text is the entry's other answers joined by newlines.

    Examples
    --------
    >>> statement_hash("Widgets  are sold.") == statement_hash("Widgets are sold.")
    True
    >>> statement_hash("Widgets are sold.")[:12]
    '105ec13fc33c'
    """
    return hashlib.sha256(normalize(text).encode("utf-8")).hexdigest()


def binding_problem(ruling: Ruling, digest: str) -> str | None:
    """Return why *ruling* does not bind to the statement whose hash is *digest*, or None.

    Examples
    --------
    >>> binding_problem(Ruling("r", "a" * 64), "a" * 64) is None
    True
    >>> binding_problem(Ruling("r", None), "b" * 4)
    'the adjudication has no statement_sha256; the statement hashes to bbbb'
    """
    if ruling.sha256 is None:
        return f"the adjudication has no statement_sha256; the statement hashes to {digest}"
    if ruling.sha256 != digest:
        held = f"the adjudication's statement_sha256 is {ruling.sha256}"
        return f"{held}; the statement hashes to {digest}"
    return None


def load_adjudication(path: Path | None) -> dict[tuple[str, str], Ruling]:
    r"""Return (entry id, kind) -> ``Ruling`` from an adjudication file.

    An adjudication records why a statement the checker judged ``partly supported``, or an other
    answer the finder found, is accepted. ``kind`` is ``new`` (the default: a found passage whose
    unsourced part is the chapter's own reasoning), ``old`` (an old claim the checker found wider
    than its source, which is the overreach the correction removed) or ``other`` (the finder's
    other answers for the entry, which do not restate the old claim). ``statement_sha256`` is
    optional here but required by ``verify`` whenever the row is used: it binds the row to the
    statement it accepts (``statement_hash``), so a changed statement is not accepted on an old
    ruling. Raise ValueError on a file or row of the wrong shape, a missing id or reason, an
    unknown kind, a hash that is not 64 lowercase hex digits, or the same (id, kind) twice.

    Examples
    --------
    >>> load_adjudication(None)
    {}
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     f = Path(tmp) / "a.yml"
    ...     _ = f.write_text("entries:\n- {id: B1, accepted_because: the advice is the page's own}")
    ...     load_adjudication(f)
    {('B1', 'new'): Ruling(reason="the advice is the page's own", sha256=None)}
    """
    if path is None:
        return {}
    out: dict[tuple[str, str], Ruling] = {}
    for row in yaml_entries(path):
        if not isinstance(row, dict):
            raise ValueError(f"{path}: an adjudication is a {type(row).__name__}, not a mapping")
        reason = str(row.get("accepted_because") or "").strip()
        if not row.get("id") or not reason:
            raise ValueError(f"{path}: every adjudication needs an id and accepted_because")
        kind = str(row.get("kind") or "new")
        if kind not in KINDS:
            raise ValueError(f"{path}: {row['id']} has kind {kind!r}; use new, old or other")
        digest = row.get("statement_sha256")
        if digest is not None and not (isinstance(digest, str) and SHA256.fullmatch(digest)):
            raise ValueError(f"{path}: {row['id']} has statement_sha256 {digest!r}; not a sha256")
        key = (str(row["id"]), kind)
        if key in out:
            raise ValueError(f"{path}: {row['id']} ({kind}) is adjudicated twice")
        out[key] = Ruling(reason, digest)
    return out


def verdict_problem(
    tid: str,
    key: dict,
    row: dict | None,
    sources: dict[str, str],
    accepted: dict[tuple[str, str], Ruling] | None = None,
) -> Problem | None:
    """Return (entry id, why) one checker verdict fails, or None when it passes.

    *sources* maps the statement's own source ids to their text rebuilt from the cache; the
    verdict's ``source`` must be one of them and its quote, of at least ``MIN_QUOTE_WORDS`` words,
    must be on it (``contains``). A statement judged ``partly supported`` passes only when
    *accepted* names its (entry, kind) and the checker gave a reason, which the adjudication
    answers; ``verify_batch`` then checks the adjudication's hash. Nothing else can be accepted:
    not a supported old claim, an unsupported or contradicted found passage, a missing verdict or
    a quote off its page.

    Examples
    --------
    >>> verdict_problem("T01", {"entry": "B1", "kind": "old"}, None, {})
    ('B1', 'B1 (old, T01): no verdict')
    >>> row = {"verdict": "contradicted", "source": "../x", "quote": "q"}
    >>> verdict_problem("T01", {"entry": "B1", "kind": "old"}, row, {"S1": "text"})[1]
    "B1 (old, T01): source '../x' is not one of the statement's sources ['S1']"
    """
    eid = key["entry"]
    label = f"{eid} ({key['kind']}, {tid})"
    if row is None:
        return eid, f"{label}: no verdict"
    raw = row.get("verdict")
    verdict = raw.strip().lower() if isinstance(raw, str) else None
    if verdict not in VERDICTS:
        return eid, f"{label}: unknown verdict {row.get('verdict')!r}"
    source = row.get("source")
    if not isinstance(source, str) or source not in sources:
        own = sorted(sources)
        return eid, f"{label}: source {source!r} is not one of the statement's sources {own}"
    if not isinstance(row.get("quote"), str):
        return eid, f"{label}: the verdict has no quote (found {row.get('quote')!r})"
    quote = normalize(row["quote"])
    words = len(quote.split())
    if words < MIN_QUOTE_WORDS:
        need = f"at least {MIN_QUOTE_WORDS} are needed"
        return eid, f"{label}: the quoted passage has {words} word(s); {need}"
    if not contains(sources[source], quote):
        return eid, f"{label}: the quoted passage is not on {source}.txt"
    reviewed = verdict == "partly supported" and (eid, key["kind"]) in (accepted or {})
    reason = row.get("reason")
    if reviewed and not (isinstance(reason, str) and reason.strip()):
        return eid, f"{label}: judged 'partly supported' with no reason, so no adjudication applies"
    if key["kind"] == "old" and verdict not in REJECT and not reviewed:
        return eid, f"{label}: the old claim was judged {verdict!r}"
    if key["kind"] == "new" and verdict != "supported" and not reviewed:
        return eid, f"{label}: the page's passage was judged {verdict!r}"
    return None


def load_keys(path: Path) -> dict[str, dict]:
    """Return a key file: statement id -> {"entry", "kind"}; raise ValueError when malformed.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     f = Path(tmp) / "batch-1.json"
    ...     _ = f.write_text('{"T01": {"entry": "B1", "kind": "maybe"}}')
    ...     load_keys(f)  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: .../batch-1.json: T01 is {'entry': 'B1', 'kind': 'maybe'}; ...
    """
    keys = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(keys, dict):
        raise ValueError(f"{path}: expected a JSON object, found {type(keys).__name__}")
    for tid, key in keys.items():
        sound = isinstance(key, dict) and isinstance(key.get("entry"), str)
        if not sound or key.get("kind") not in ("old", "new"):
            raise ValueError(f"{path}: {tid} is {key!r}; expected an entry and a kind old or new")
    return keys


def verify_batch(
    folder: Path,
    keys: dict[str, dict],
    entries: dict[str, dict],
    found: dict[str, dict],
    rebuild: Callable[[str], str],
    accepted: dict[tuple[str, str], Ruling],
) -> Outcome:
    r"""Check one checker batch's statements, source files and verdicts for the keys given.

    A statement must still be the entry's old claim (``kind: old``) or the finder's passage
    (``kind: new``), and its sources must pass ``statement_sources``; only then is its verdict
    judged. A ``partly supported`` verdict that passes was passed by its adjudication, which must
    then bind to the statement (``binding_problem``) and is returned as used.

    Examples
    --------
    >>> import tempfile
    >>> packet = "## T01\n\n> Edited.\n\n- Sources: `sources/S1.txt`\n"
    >>> entries = {"B1": {"id": "B1", "old_claim": "Widgets were retired.", "sources": []}}
    >>> keys = {"T01": {"entry": "B1", "kind": "old"}}
    >>> with tempfile.TemporaryDirectory() as tmp:
    ...     _ = (Path(tmp) / "statements.md").write_text(packet)
    ...     verify_batch(Path(tmp), keys, entries, {}, str, {}).problems
    [('B1', "B1 (old, T01): the packed statement is not the entry's old claim")]
    """
    packed = parse_statements((folder / "statements.md").read_text(encoding="utf-8"))
    rows = load_rows(folder, "verdicts.json")
    problems: list[Problem] = []
    used: set[tuple[str, str]] = set()
    for tid, key in keys.items():
        eid, kind = key["entry"], key["kind"]
        label = f"{eid} ({kind}, {tid})"
        if tid not in packed:
            problems.append((eid, f"{label}: statements.md has no statement {tid}"))
            continue
        text, sids = packed[tid]
        row = found.get(eid)
        quote = (row or {}).get("quote")
        expected = entries[eid]["old_claim"] if kind == "old" else quote
        if isinstance(expected, str) and normalize(text) != normalize(expected):
            what = "the entry's old claim" if kind == "old" else "the passage in found.json"
            problems.append((eid, f"{label}: the packed statement is not {what}"))
            continue
        sources, why = statement_sources(folder, sids, entries[eid], rebuild)
        if why:
            problems.append((eid, f"{label}: {why}"))
            continue
        problem = verdict_problem(tid, key, rows.get(tid), sources, accepted)
        if problem:
            problems.append(problem)
        elif str(rows[tid].get("verdict", "")).strip().lower() == "partly supported":
            why = binding_problem(accepted[(eid, kind)], statement_hash(text))
            if why:
                problems.append((eid, f"{label}: {why}"))
            else:
                used.add((eid, kind))
    return Outcome(problems, used)


def finder_outcome(
    entry: dict,
    row: dict | None,
    dist: Path,
    demos: Path,
    accepted: dict[tuple[str, str], Ruling],
) -> Outcome:
    """Check an entry's pages and finder row: no listed page or demo keeps the old claim, the
    quote and other answers are on their page, and the other answers are reviewed.

    An other answer fails unless *accepted* has (entry id, ``other``) bound to the other answers
    (``statement_hash`` of them joined by newlines); that adjudication is then returned as used.

    Examples
    --------
    >>> entry = {"id": "B1", "old_claim": "o", "pages": []}
    >>> finder_outcome(entry, None, Path("."), Path("."), {})
    Outcome(problems=[('B1', 'B1: the finder returned no passage')], used=set())
    """
    eid = entry["id"]
    problems = old_claim_problems(entry, dist, demos) + placement_problems(entry, row, dist, demos)
    others = other_answers(row)
    if others and (eid, "other") in accepted:
        why = binding_problem(accepted[(eid, "other")], statement_hash("\n".join(others)))
        if why:
            return Outcome(problems + [(eid, f"{eid} (other): {why}")], set())
        return Outcome(problems, {(eid, "other")})
    where = (row or {}).get("page")
    problems += [
        (eid, f"{eid}: an other answer on {where} is not reviewed (adjudicate kind other): {o}")
        for o in others
    ]
    return Outcome(problems, set())


def verify(
    entries: list[dict],
    out: Path,
    dist: Path,
    demos: Path,
    manifests: list[Path],
    accepted: dict[tuple[str, str], Ruling] | None = None,
) -> Outcome:
    """Return every problem with the passages, packets and verdicts, and the adjudications used.

    Each found passage is looked up on the built page again, since pages change after packing, and
    each checker's packet is rebuilt from the spec, ``found.json`` and the cache. Every entry needs
    exactly one old and one new statement across the key files. Keys for entries outside *entries*
    are skipped, so ``--entries`` limits a verify as well. Raise ValueError on no entries.

    Examples
    --------
    >>> entry = {"id": "B1", "old_claim": "o", "pages": []}
    >>> verify([entry], Path("/nonexistent"), Path("."), Path("."), []).problems
    [('B1', 'B1: the finder returned no passage'), ('B1', 'B1: no statement was packed')]
    """
    if not entries:
        raise ValueError("verify needs at least one entry")
    accepted = accepted or {}
    by_id = {e["id"]: e for e in entries}
    rebuild = functools.cache(lambda url: normalize(source_text(url, manifests)))
    found = load_rows(out / "find", "batch-*/found.json")
    problems: list[Problem] = []
    used: set[tuple[str, str]] = set()
    for entry in entries:
        outcome = finder_outcome(entry, found.get(entry["id"]), dist, demos, accepted)
        problems, used = problems + outcome.problems, used | outcome.used
    kinds: dict[str, list[str]] = {eid: [] for eid in by_id}
    for key_path in sorted((out / "keys").glob("batch-*.json")):
        keys = {t: k for t, k in load_keys(key_path).items() if k["entry"] in by_id}
        for key in keys.values():
            kinds[key["entry"]].append(key["kind"])
        if keys:
            folder = out / "check" / key_path.stem
            outcome = verify_batch(folder, keys, by_id, found, rebuild, accepted)
            problems, used = problems + outcome.problems, used | outcome.used
    for eid, packed in kinds.items():
        if not packed:
            problems.append((eid, f"{eid}: no statement was packed"))
        elif sorted(packed) != ["new", "old"]:
            old, new = packed.count("old"), packed.count("new")
            counts = f"{old} old and {new} new statements were packed"
            problems.append((eid, f"{eid}: {counts}; each entry needs exactly one of each"))
    return Outcome(problems, used)


def report(entries: list[dict], outcome: Outcome, accepted: dict[tuple[str, str], Ruling]) -> str:
    """Return verify's report: problems, used and unused adjudications, and the pass count.

    Examples
    --------
    >>> accepted = {
    ...     ("B1", "new"): Ruling("own reasoning", None),
    ...     ("B1", "old"): Ruling("named the overreach", None),
    ... }
    >>> print(report([{"id": "B1"}], Outcome([], {("B1", "new")}), accepted))
    blind-check: B1 (new) accepted on review: own reasoning
    blind-check: B1 (old) adjudication not used: named the overreach
    blind-check: 1/1 corrections pass (1 of them with a statement accepted on review)
    """
    ids = {e["id"] for e in entries}
    lines = [message for _, message in outcome.problems]
    for eid, kind in sorted(outcome.used):
        reason = accepted[(eid, kind)].reason
        lines.append(f"blind-check: {eid} ({kind}) accepted on review: {reason}")
    for eid, kind in sorted(k for k in accepted if k[0] in ids and k not in outcome.used):
        reason = accepted[(eid, kind)].reason
        lines.append(f"blind-check: {eid} ({kind}) adjudication not used: {reason}")
    failed = {eid for eid, _ in outcome.problems}
    reviewed = {eid for eid, _ in outcome.used} - failed
    lines.append(
        f"blind-check: {len(ids - failed)}/{len(ids)} corrections pass"
        f" ({len(reviewed)} of them with a statement accepted on review)"
    )
    return "\n".join(lines)


def run(args: argparse.Namespace) -> int:
    """Run one command; return its exit code. Errors propagate to ``main``.

    Examples
    --------
    >>> run(argparse.Namespace(command="verify", spec=Path("/nonexistent.yml")))
    Traceback (most recent call last):
    FileNotFoundError: [Errno 2] No such file or directory: '/nonexistent.yml'
    """
    entries = select_entries(load_spec(args.spec), getattr(args, "entries", None))
    force = getattr(args, "force", False)
    if args.command == "find-pack":
        folders = find_pack(entries, args.out, args.batch_size, args.dist, args.demos, force)
        print(f"blind-check: {len(entries)} topics in {len(folders)} finder batch(es)")
        return 0
    if args.command == "check-pack":
        found = load_rows(args.out / "find", "batch-*/found.json")
        problems: list[Problem] = []
        others = 0
        for entry in entries:
            row = found.get(entry["id"])
            problems += old_claim_problems(entry, args.dist, args.demos)
            problems += placement_problems(entry, row, args.dist, args.demos)
            for other in other_answers(row):
                print(f"blind-check: {entry['id']} other answer on {row.get('page')}: {other}")
                others += 1
        if others:
            print(f"blind-check: verify fails on these {others} other answer(s) unless", end=" ")
            print("an adjudication of kind other accepts each entry's")
        if problems:
            print("\n".join(message for _, message in problems))
            print(f"blind-check: {len(problems)} finder passage(s) failed; nothing packed")
            return 1
        folders = check_pack(entries, found, args.out, args.batch_size, args.manifest, force)
        print(f"blind-check: {2 * len(entries)} statements in {len(folders)} checker batch(es)")
        return 0
    accepted = load_adjudication(getattr(args, "adjudication", None))
    outcome = verify(entries, args.out, args.dist, args.demos, args.manifest, accepted)
    print(report(entries, outcome, accepted))
    return 1 if outcome.problems else 0


def main(argv: list[str] | None = None) -> int:
    """Parse the arguments and run; return 0, 1 or 2.

    Examples
    --------
    >>> main(["verify", "--out", "/nonexistent", "--spec", "/nonexistent.yml"])
    2
    """
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("command", choices=["find-pack", "check-pack", "verify"])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--spec", type=Path, default=SPEC)
    parser.add_argument("--batch-size", type=int, default=9)
    parser.add_argument("--dist", type=Path, default=DIST)
    parser.add_argument("--demos", type=Path, default=DEMOS)
    parser.add_argument("--manifest", type=Path, action="append", default=None)
    parser.add_argument("--entries", help="comma-separated spec ids to run (default: all)")
    parser.add_argument("--adjudication", type=Path, help="reviewed statements, other answers")
    parser.add_argument(
        "--force", action="store_true", help="let a pack command delete agent output"
    )
    args = parser.parse_args(argv)
    args.manifest = args.manifest or [MANIFEST]
    try:
        return run(args)
    except (ValueError, OSError, KeyError, yaml.YAMLError, json.JSONDecodeError) as exc:
        print(f"blind-check: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
