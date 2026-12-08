#!/usr/bin/env python3
"""Check a chapter against the house shape (CLAUDE.md, "Chapter shape" and "Frontmatter").

Writers cannot run the site build, so this check gives them, on their own file, the parts of the
build's ``validate`` step and the house rules that a single file decides:

- **Frontmatter:** it parses; every required key is present; ``part`` matches the guide;
  ``chapter`` matches the ``NN-`` file prefix; ``slug`` is kebab-case; ``freshness``,
  ``volatility``, the schema enums and ``paradigms`` (a non-empty list) hold allowed values; every
  LOS id has the guide's prefix and the chapter number, and no id repeats; ``draft`` is ``true``
  when ``--require-draft`` is given.
- **LOS and anchors:** the set of ``los[].anchor`` slugs equals the set of
  ``{/* anchor: slug */}`` markers in the body (validate check #9), no two objectives share an
  anchor, and each marker sits alone on the line directly below a ``##`` heading.
- **Section order:** ``<YouWillLearn``, a ``Predict ...:`` prompt after ``</YouWillLearn>``,
  ``<Pitfall``, the first anchored section, a ``client:visible`` island, ``<Practice`` with its
  "One defensible answer" summary, ``## How this is graded``, ``### Industry variation`` and
  ``## Stretch:`` appear in that order.
- **Grading:** the grading section has one bullet per rubric dimension (all four) and marks
  exactly one as weighted (``(weighted)`` or "weighted dimension"); ``Industry variation`` has
  three or four segment bullets.
- **Authored demo:** every ``<ScenarioQuiz>`` tag, on one line or several, names its data as
  ``data={identifier}`` imported from ``../../data/``; a tag the check cannot resolve is a problem.
  The data file has a name, a note and items; each item has a unique id, a prompt, distinct
  candidates, a correct answer that is one of them, an explanation and a principle.
- **Length cues:** a correct answer much longer than the others is a warning. A quiz fails when
  its correct answer is the strict longest candidate in so many items that chance would give that
  many or more with probability below ``LONGEST_ALPHA``; the same test for the strict shortest
  gives a warning. Limit: a small quiz cannot fail, however its lengths fall. With four candidates per item a quiz needs three
  items (all three longest has probability 1/64); with three, three items (1/27); with two, five
  items (1/32).

Fenced code blocks are ignored, so an example of the shape inside one is not read as the shape.

Usage::

    python3 scripts/research/check_chapter_shape.py FILE.mdx [FILE.mdx ...] [--require-draft]
    python3 scripts/research/check_chapter_shape.py --all

``--all`` checks every chapter of every guide folder under ``src/content/`` except those in
``UNSHAPED``, and requires ``draft: true`` in every guide not in ``ACCEPTED`` (CLAUDE.md rule 10).

Exit 0 when every file passes (warnings allowed), 1 when one has a problem, 2 on unreadable input.
Every file is checked even after one is unreadable.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_chapter_sources import FRONT_MATTER, tag_end  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
CONTENT = REPO / "src" / "content"
NOT_CHAPTERS = frozenset({"frontmatter"})  # the site's front pages, not a guide
UNSHAPED = frozenset({"evaluation"})  # the June chapters predate the shape (inline anchors)
# Guides the owner has accepted (CLAUDE.md rule 10). With --all, every chapter of any other guide
# must be draft: true. The owner adds a guide here in the pull request that flips its drafts.
ACCEPTED = frozenset(
    {"evaluation", "llm-app-engineering", "production-ai-systems", "working-with-ai"}
)
GUIDE_PARTS = {
    "evaluation": (1, "EVAL"),
    "llm-app-engineering": (2, "LAE"),
    "production-ai-systems": (3, "PAS"),
    "working-with-ai": (4, "WAI"),
    "interview-loops": (5, "LOOP"),
    "agent-engineering": (6, "AGE"),
    "llm-foundations": (7, "LLMF"),
}
REQUIRED_KEYS = (
    "title", "slug", "part", "chapter", "description", "freshness", "volatility",
    "last_verified", "tags", "sources", "draft", "mode", "target", "ordering", "commitment",
    "paradigms", "research_debt_addressed", "task_classes", "provenance", "los",
)  # fmt: skip
FRESHNESS = {"experimental-result", "literature-survey", "theoretical", "reference"}
VOLATILITY = {"stable-principle", "architectural-pattern", "feature-surface"}
# The content schema's enums (src/content.config.ts): a value outside them fails the build.
ENUMS = {
    "mode": {"tutorial", "how-to", "reference", "explanation"},
    "target": {"retention", "transfer", "both"},
    "ordering": {"concept-first", "problem-first", "construction-first"},
    "commitment": {"long-lived", "frozen", "career-stage"},
}
PARADIGMS = {"default", "udl", "srl", "andragogy"}
BLOOM = {"define", "explain", "calculate", "compare", "analyze", "design"}
DIMENSIONS = ("Technical Correctness", "Trade-off Awareness", "Evaluation Rigor", "Communication")
ANCHOR = re.compile(r"\{\s*/\*\s*anchor:\s*([^\s*]+)\s*\*/\s*\}")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
PREDICT = re.compile(r"\bPredict\b[^:\n]{0,40}:")  # "Predict:", "Predict, before reading on:"
WEIGHTED = re.compile(r"\(weighted\)|\bweighted dimension\b")
JSON_IMPORT = re.compile(r"""^import\s+(\w+)\s+from\s+['"](\.\./\.\./data/[\w./-]+\.json)['"]""")
QUIZ_TAG = re.compile(r"<ScenarioQuiz\b")
QUIZ_DATA = re.compile(r"\bdata\s*=\s*\{\s*(\w+)\s*\}")
LENGTH_CUE = 1.5  # a correct answer this many times the others' mean length is a cue
LONGEST_ALPHA = 0.05  # fail a quiz whose correct answers are longest more often than chance allows


def split_front_matter(text: str) -> tuple[dict[str, Any], list[str], int]:
    """Return the parsed front matter, the body lines and the body's first line number.

    Parameters
    ----------
    text : str
        The whole chapter file.

    Returns
    -------
    tuple of (dict, list of str, int)
        The front matter mapping, the body split into lines, and the 1-based line number of the
        body's first line in the file.

    Raises
    ------
    ValueError
        If the file has no front matter fence, or the front matter is not a YAML mapping (an
        empty block, ``---`` then ``---``, is not one).

    Examples
    --------
    >>> fm, body, start = split_front_matter("---\\ntitle: T\\n---\\n# H\\n")
    >>> fm["title"], body, start
    ('T', ['# H'], 4)
    >>> split_front_matter("---\\n---\\ntitle: T\\n---\\n")
    Traceback (most recent call last):
    ValueError: front matter must be a mapping, got NoneType
    """
    match = FRONT_MATTER.match(text)
    if not match:
        raise ValueError("no front matter: the file must open with a --- fenced YAML block")
    try:
        front = yaml.safe_load(match.group(1) or "")
    except yaml.YAMLError as exc:
        raise ValueError(f"front matter does not parse: {exc}") from exc
    if not isinstance(front, dict):
        raise ValueError(f"front matter must be a mapping, got {type(front).__name__}")
    start = text[: match.end()].count("\n") + 1
    return front, text[match.end() :].splitlines(), start


def blank_fences(lines: list[str]) -> list[str]:
    """Return the lines with every fenced code block blanked, keeping line numbers.

    As in CommonMark, a block opened by a run of backticks or tildes closes only on a line holding
    a run of the same character at least as long and nothing else; a backtick line whose info
    string contains a backtick (```` ```code``` ````) opens no block. An unclosed block runs to
    the end of the body.

    Parameters
    ----------
    lines : list of str
        Body lines.

    Returns
    -------
    list of str
        The same number of lines; those inside a fence (fence lines included) are empty.

    Examples
    --------
    >>> blank_fences(["a", "```", "<Pitfall>", "```", "b"])
    ['a', '', '', '', 'b']
    >>> blank_fences(["````mdx", "```", "<Pitfall>", "```", "````", "b"])
    ['', '', '', '', '', 'b']
    >>> blank_fences(["```", "~~~", "<Pitfall>", "~~~", "```", "b"])
    ['', '', '', '', '', 'b']
    """
    out: list[str] = []
    fence = ""  # the run that opened the current block; "" outside one
    for line in lines:
        match = FENCE.match(line)
        if not fence:
            run, info = (match.group(1), match.group(2)) if match else ("", "")
            if run and not (run[0] == "`" and "`" in info):
                fence = run
                out.append("")
            else:
                out.append(line)
            continue
        if (
            match
            and match.group(1)[0] == fence[0]
            and len(match.group(1)) >= len(fence)
            and not match.group(2).strip()
        ):
            fence = ""
        out.append("")
    return out


def is_one_of(value: Any, allowed: frozenset[str] | set[str]) -> bool:
    """Return whether *value* is a string in *allowed*; a list or mapping is never one.

    Parameters
    ----------
    value : Any
        A front matter value, possibly a list or mapping written by mistake.
    allowed : set of str
        The allowed strings.

    Returns
    -------
    bool
        True only for a string member of *allowed*.

    Examples
    --------
    >>> is_one_of("tutorial", {"tutorial"}), is_one_of(["tutorial"], {"tutorial"})
    (True, False)
    """
    return isinstance(value, str) and value in allowed


def check_front_matter(front: dict[str, Any], path: Path, require_draft: bool) -> list[str]:
    """Return problems in a chapter's front matter.

    Parameters
    ----------
    front : dict
        Parsed front matter.
    path : Path
        The chapter file; its folder names the guide and its ``NN-`` prefix the chapter.
    require_draft : bool
        When true, ``draft`` must be ``true`` (a new chapter before acceptance, CLAUDE.md rule 10).

    Returns
    -------
    list of str
        One message per problem; empty when the front matter passes.

    Examples
    --------
    >>> check_front_matter({}, Path("src/content/interview-loops/00-x.mdx"), False)[0]
    'missing front matter key: title'
    """
    problems = [f"missing front matter key: {key}" for key in REQUIRED_KEYS if key not in front]
    guide = path.resolve().parent.name  # resolved, so a bare file name inside the folder works
    if guide not in GUIDE_PARTS:
        return problems + [f"unknown guide folder {guide!r}; expected one of {sorted(GUIDE_PARTS)}"]
    part, prefix = GUIDE_PARTS[guide]
    # type() is int, not isinstance: YAML's true and false are bools, and bool subclasses int.
    if "part" in front and (type(front["part"]) is not int or front["part"] != part):
        problems.append(f"part is {front['part']!r}; guide {guide} is part {part}")
    number = re.match(r"^(\d+)-", path.name)
    if not number:
        problems.append(f"file name {path.name!r} has no NN- chapter prefix")
    elif "chapter" in front and (
        type(front["chapter"]) is not int or front["chapter"] != int(number.group(1))
    ):
        problems.append(f"chapter is {front['chapter']!r}; the file prefix says {number.group(1)}")
    if "slug" in front and not (isinstance(front["slug"], str) and KEBAB.match(front["slug"])):
        problems.append(f"slug {front['slug']!r} is not kebab-case")
    if "freshness" in front and not is_one_of(front["freshness"], FRESHNESS):
        problems.append(f"freshness {front['freshness']!r} not in {sorted(FRESHNESS)}")
    if "volatility" in front and not is_one_of(front["volatility"], VOLATILITY):
        problems.append(f"volatility {front['volatility']!r} not in {sorted(VOLATILITY)}")
    for key, allowed in ENUMS.items():
        if key in front and not is_one_of(front[key], allowed):
            problems.append(f"{key} {front[key]!r} not in {sorted(allowed)}")
    paradigms = front.get("paradigms")
    if "paradigms" in front and not (
        isinstance(paradigms, list)
        and paradigms
        and all(is_one_of(x, PARADIGMS) for x in paradigms)
    ):
        problems.append(
            f"paradigms {paradigms!r} must be a non-empty list drawn from {sorted(PARADIGMS)}"
        )
    if require_draft and front.get("draft") is not True:
        problems.append(f"draft is {front.get('draft')!r}; a new chapter must be draft: true")
    los = front.get("los")
    if "los" in front and not (isinstance(los, list) and los):
        problems.append("los must be a non-empty list")
    elif isinstance(los, list):
        chapter = front.get("chapter")
        pattern = re.compile(rf"^{prefix}-{re.escape(str(chapter))}\.\d+$")
        ids: set[str] = set()
        for row in los:
            row_id = row.get("id") if isinstance(row, dict) else None
            if not (isinstance(row_id, str) and pattern.match(row_id)):
                problems.append(f"los id {row_id!r} does not match {prefix}-{chapter}.<n>")
            if isinstance(row_id, str):
                if row_id in ids:
                    problems.append(f"los id {row_id!r} repeats")
                ids.add(row_id)
            if not isinstance(row, dict):
                continue
            if not is_one_of(row.get("bloom"), BLOOM):
                problems.append(f"los {row_id}: bloom {row.get('bloom')!r} not in {sorted(BLOOM)}")
            for key in ("statement", "anchor"):
                if not (isinstance(row.get(key), str) and row[key].strip()):
                    problems.append(f"los {row_id}: missing or empty {key!r}")
    return problems


def check_anchors(front: dict[str, Any], body: list[str], start: int) -> list[str]:
    """Return problems pairing ``los[].anchor`` slugs with the body's anchor markers.

    Parameters
    ----------
    front : dict
        Parsed front matter.
    body : list of str
        Body lines, fences blanked.
    start : int
        The 1-based file line number of ``body[0]``.

    Returns
    -------
    list of str
        Dangling objectives, orphan markers, duplicate markers, an anchor that two objectives
        share, and markers not alone on the line directly below a ``##`` heading. A row with no
        anchor string is reported by ``check_front_matter``, not here.

    Examples
    --------
    >>> check_anchors({"los": [{"anchor": "a"}]}, ["## A", "{/* anchor: a */}"], 1)
    []
    >>> check_anchors({"los": [{"anchor": "a"}]}, ["## A {/* anchor: a */}"], 1)[0]
    'line 1: anchor marker must be alone on the line below a ## heading, not on the heading'
    >>> check_anchors({"los": [{"anchor": "a"}, {"anchor": "a"}]}, ["## A", "{/* anchor: a */}"], 1)
    ["los anchor 'a' is declared by 2 objectives; each needs its own section"]
    """
    problems: list[str] = []
    los = front.get("los")
    rows: list[Any] = los if isinstance(los, list) else []
    anchors = [
        row.get("anchor")
        for row in rows
        if isinstance(row, dict) and isinstance(row.get("anchor"), str) and row["anchor"].strip()
    ]
    declared = set(anchors)
    for slug in sorted(declared):
        if anchors.count(slug) > 1:
            problems.append(
                f"los anchor {slug!r} is declared by {anchors.count(slug)} objectives; "
                "each needs its own section"
            )
    seen: dict[str, int] = {}
    for i, line in enumerate(body):
        for match in ANCHOR.finditer(line):
            slug, number = match.group(1), start + i
            if slug in seen:
                problems.append(f"line {number}: anchor {slug!r} repeats line {seen[slug]}")
            seen.setdefault(slug, number)
            if line.lstrip().startswith("#"):
                problems.append(
                    f"line {number}: anchor marker must be alone on the line below a ## heading, "
                    "not on the heading"
                )
            elif line.strip() != match.group(0) or i == 0 or not body[i - 1].startswith("## "):
                problems.append(
                    f"line {number}: anchor {slug!r} must be alone on the line directly below a "
                    "## heading"
                )
    for slug in sorted(declared - set(seen), key=str):
        problems.append(f"los anchor {slug!r} has no {{/* anchor: {slug} */}} marker")
    for slug in sorted(set(seen) - declared):
        problems.append(f"line {seen[slug]}: anchor marker {slug!r} has no los[].anchor")
    return problems


def first_line(body: list[str], test: Callable[[str], bool], after: int = -1) -> int | None:
    """Return the index of the first body line after ``after`` for which ``test`` holds.

    Parameters
    ----------
    body : list of str
        Body lines.
    test : callable
        Takes one line; true for the line sought.
    after : int, optional
        Search from the line after this index; -1 (the default) searches from the first line.

    Returns
    -------
    int or None
        The index of the first matching line, or None when no line after ``after`` matches.

    Examples
    --------
    >>> first_line(["a", "b", "a"], lambda s: s == "a", after=0)
    2
    >>> first_line(["a"], lambda s: s == "z") is None
    True
    """
    for i in range(after + 1, len(body)):
        if test(body[i]):
            return i
    return None


def check_order(body: list[str], start: int) -> list[str]:
    """Return problems with the presence and order of the §5 shape's markers.

    Parameters
    ----------
    body : list of str
        Body lines, fences blanked.
    start : int
        The 1-based file line number of ``body[0]``.

    Returns
    -------
    list of str
        A message for each marker that is missing or comes before the one it must follow. The
        Predict prompt is sought after ``</YouWillLearn>``, so a learning objective that says
        "predict" does not count, and it must read ``Predict ...:`` ("unpredictable" does not).

    Examples
    --------
    >>> check_order(["## How this is graded"], 1)[0]
    'missing <YouWillLearn (step 1 of the chapter shape)'
    >>> check_order(["<YouWillLearn>", "- predict X", "</YouWillLearn>", "<Pitfall>"], 1)[0]
    'missing a Predict prompt (step 2 of the chapter shape)'
    """
    steps: list[tuple[str, Callable[[str], bool]]] = [
        ("<YouWillLearn", lambda s: s.lstrip().startswith("<YouWillLearn")),
        ("a Predict prompt", lambda s: bool(PREDICT.search(s))),
        ("<Pitfall", lambda s: s.lstrip().startswith("<Pitfall")),
        ("an anchored ## section", lambda s: bool(ANCHOR.search(s))),
        ("a client:visible island", lambda s: "client:visible" in s),
        ("<Practice", lambda s: s.lstrip().startswith("<Practice")),
        ("<summary>One defensible answer</summary>", lambda s: "One defensible answer" in s),
        ("## How this is graded", lambda s: s.strip() == "## How this is graded"),
        ("### Industry variation", lambda s: s.strip() == "### Industry variation"),
        ("## Stretch:", lambda s: s.startswith("## Stretch:")),
    ]
    problems: list[str] = []
    after = -1
    for n, (name, test) in enumerate(steps, start=1):
        index = first_line(body, test, after)
        if index is None:
            anywhere = first_line(body, test)
            where = (
                ""
                if anywhere is None
                else f" after the previous step (it is at line {start + anywhere})"
            )
            problems.append(f"missing {name}{where} (step {n} of the chapter shape)")
            continue
        after = index
        if n == 1:  # the steps after the objectives start after their closing tag
            close = first_line(body, lambda s: "</YouWillLearn>" in s, index - 1)
            if close is None:
                problems.append("<YouWillLearn is never closed by </YouWillLearn> (step 1)")
            else:
                after = close
    return problems


def section(body: list[str], heading: str, stop: tuple[str, ...]) -> list[str]:
    """Return the lines under ``heading`` up to the first line that starts with a ``stop`` prefix.

    Parameters
    ----------
    body : list of str
        Body lines.
    heading : str
        The heading line, matched after stripping whitespace.
    stop : tuple of str
        Line prefixes that end the section.

    Returns
    -------
    list of str
        The section's lines; empty when the heading is absent.

    Examples
    --------
    >>> section(["## A", "x", "### B", "y"], "## A", ("## ", "### "))
    ['x']
    """
    index = first_line(body, lambda s: s.strip() == heading)
    if index is None:
        return []
    out: list[str] = []
    for line in body[index + 1 :]:
        if line.startswith(stop):
            break
        out.append(line)
    return out


def check_grading(body: list[str]) -> list[str]:
    """Return problems in ``## How this is graded`` and ``### Industry variation``.

    Parameters
    ----------
    body : list of str
        Body lines, fences blanked.

    Returns
    -------
    list of str
        Missing dimensions, a weighted mark (``(weighted)`` or "weighted dimension") on other
        than exactly one dimension bullet, and an Industry variation list that is not three or
        four segments. A missing heading is left to ``check_order``, which reports it once.

    Examples
    --------
    >>> lines = ["## How this is graded"] + [f"- **{d}**" for d in DIMENSIONS]
    >>> check_grading(lines)[0]
    'How this is graded: 0 bullets are marked weighted; exactly one must be'
    >>> check_grading(["no grading section here"])
    []
    """
    problems: list[str] = []
    if first_line(body, lambda s: s.strip() == "## How this is graded") is not None:
        grading = section(body, "## How this is graded", ("## ", "### "))
        bullets = [
            line
            for line in grading
            if any(line.startswith(f"- **{dimension}**") for dimension in DIMENSIONS)
        ]
        for dimension in DIMENSIONS:
            if not any(line.startswith(f"- **{dimension}**") for line in bullets):
                problems.append(f"How this is graded: no bullet opens with **{dimension}**")
        weighted = sum(bool(WEIGHTED.search(line)) for line in bullets)
        if weighted != 1:
            problems.append(
                f"How this is graded: {weighted} bullets are marked weighted; exactly one must be"
            )
    industry = section(body, "### Industry variation", ("## ", "### "))
    segments = sum(line.startswith("- ") for line in industry)
    if body and first_line(body, lambda s: s.strip() == "### Industry variation") is not None:
        if not 3 <= segments <= 4:
            problems.append(f"Industry variation: {segments} segments; the shape asks for 3 or 4")
    return problems


def longest_tail(chances: list[float], observed: int) -> float:
    """Return the chance of at least ``observed`` successes in independent trials.

    Each trial is one quiz item; its success is "the correct answer is the strict longest" (or,
    for the shortness check, the strict shortest), with probability ``1 / len(candidates)`` if
    lengths carried no information. The count is Poisson-binomial; this sums its upper tail by
    dynamic programming.

    Parameters
    ----------
    chances : list of float
        Per-item success probabilities, each in [0, 1].
    observed : int
        The number of items where the correct answer is the strict longest.

    Returns
    -------
    float
        P(count >= observed).

    Examples
    --------
    >>> round(longest_tail([0.25] * 6, 4), 4)
    0.0376
    >>> longest_tail([0.25] * 3, 0)
    1.0
    """
    if any(not 0.0 <= c <= 1.0 for c in chances):
        raise ValueError(f"chances must lie in [0, 1], got {chances}")
    dist = [1.0]
    for c in chances:
        nxt = [0.0] * (len(dist) + 1)
        for k, mass in enumerate(dist):
            nxt[k] += mass * (1 - c)
            nxt[k + 1] += mass * c
        dist = nxt
    return min(1.0, sum(dist[max(observed, 0) :]))


def check_quiz(data: Any, name: str) -> tuple[list[str], list[str]]:
    """Return (problems, warnings) for one ``ScenarioQuiz`` data object.

    Parameters
    ----------
    data : Any
        The parsed JSON.
    name : str
        The file name, for messages.

    Returns
    -------
    tuple of (list of str, list of str)
        Shape problems (including a correct answer that is the longest candidate more often than
        chance allows), and length-cue warnings (one item much longer than the others; a correct
        answer that is the shortest more often than chance allows).

    Examples
    --------
    >>> item = {"id": "a", "prompt": "p", "candidates": ["x", "y"], "correct": "z",
    ...         "explanation": "e", "principle": "q"}
    >>> check_quiz({"name": "n", "note": "m", "items": [item]}, "d.json")[0]
    ["d.json item 'a': correct answer is not one of the candidates"]
    """
    problems: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return [f"{name}: top level must be an object"], warnings
    for key in ("name", "note"):
        if not (isinstance(data.get(key), str) and data[key].strip()):
            problems.append(f"{name}: missing or empty {key!r}")
    items = data.get("items")
    if not (isinstance(items, list) and items):
        return problems + [f"{name}: items must be a non-empty list"], warnings
    ids: set[str] = set()
    for n, item in enumerate(items):
        if not isinstance(item, dict):
            problems.append(f"{name} item {n}: must be an object")
            continue
        label = f"{name} item {item.get('id', n)!r}"
        for key in ("id", "prompt", "correct", "explanation", "principle"):
            if not (isinstance(item.get(key), str) and item[key].strip()):
                problems.append(f"{label}: missing or empty {key!r}")
        item_id = item.get("id")
        if isinstance(item_id, str):
            if item_id in ids:
                problems.append(f"{label}: id repeats")
            ids.add(item_id)
        candidates = item.get("candidates")
        if not (isinstance(candidates, list) and len(candidates) >= 2):
            problems.append(f"{label}: candidates must be a list of at least two")
            continue
        if not all(isinstance(c, str) and c.strip() for c in candidates):
            problems.append(f"{label}: every candidate must be a non-empty string")
            continue
        if len(set(candidates)) != len(candidates):
            problems.append(f"{label}: candidates repeat")
        if item.get("correct") not in candidates:
            problems.append(f"{label}: correct answer is not one of the candidates")
            continue
        others = [len(c) for c in candidates if c != item["correct"]]
        if others and len(item["correct"]) > LENGTH_CUE * (sum(others) / len(others)):
            warnings.append(
                f"{label}: the correct answer is {len(item['correct'])} characters, more than "
                f"{LENGTH_CUE}x the others' mean ({sum(others) / len(others):.0f}); length is a cue"
            )
    scored = [
        item
        for item in items
        if isinstance(item, dict)
        and isinstance(item.get("candidates"), list)
        and all(isinstance(c, str) for c in item["candidates"])
        and len(set(item["candidates"])) >= 2
        and item.get("correct") in item["candidates"]
    ]
    longest = sum(
        len(i["correct"]) > max(len(c) for c in i["candidates"] if c != i["correct"])
        for i in scored
    )
    shortest = sum(
        len(i["correct"]) < min(len(c) for c in i["candidates"] if c != i["correct"])
        for i in scored
    )
    chances = [1 / len(i["candidates"]) for i in scored]
    tail = longest_tail(chances, longest)
    if scored and tail < LONGEST_ALPHA:
        problems.append(
            f"{name}: the correct answer is the longest candidate in {longest} of {len(scored)} "
            f"items; chance would give that or more with probability {tail:.3f} "
            f"(< {LONGEST_ALPHA}). Length is a cue: shorten correct answers or lengthen others"
        )
    low_tail = longest_tail(chances, shortest)
    if scored and low_tail < LONGEST_ALPHA:
        warnings.append(
            f"{name}: the correct answer is the shortest candidate in {shortest} of {len(scored)} "
            f"items; chance would give that or more with probability {low_tail:.3f} "
            f"(< {LONGEST_ALPHA}). Shortness is a cue too: vary which candidate is shortest"
        )
    return problems, warnings


def check_demos(path: Path, body: list[str], start: int = 1) -> tuple[list[str], list[str]]:
    """Return (problems, warnings) for the ``ScenarioQuiz`` data files the chapter renders.

    A ``<ScenarioQuiz>`` tag may span several lines. A tag with no ``data={identifier}`` that an
    ``import ... from '../../data/....json'`` line resolves is a problem, never a skip.

    Parameters
    ----------
    path : Path
        The chapter file; data imports are resolved from its folder.
    body : list of str
        Body lines, fences blanked.
    start : int, optional
        The 1-based file line number of ``body[0]``, for messages.

    Returns
    -------
    tuple of (list of str, list of str)
        Problems (an unresolvable tag, an unreadable data file, the quiz's shape problems) and
        the quiz's length-cue warnings.

    Examples
    --------
    >>> check_demos(Path("x.mdx"), ["no quiz here"])
    ([], [])
    >>> tag = ["<ScenarioQuiz", "  client:visible", "  data={q.items}", "/>"]
    >>> check_demos(Path("x.mdx"), ["text", *tag])[0][0]  # doctest: +ELLIPSIS
    'line 2: <ScenarioQuiz> has no data={identifier} this check can resolve; ...'
    """
    imports: dict[str, str] = {}
    for line in body:
        match = JSON_IMPORT.match(line)
        if match:
            imports[match.group(1)] = match.group(2)
    problems: list[str] = []
    warnings: list[str] = []
    text = "\n".join(body)
    for tag in QUIZ_TAG.finditer(text):
        where = "line " + str(start + text.count("\n", 0, tag.start()))
        end = tag_end(text, tag.end())
        if end == -1:
            problems.append(f"{where}: <ScenarioQuiz> tag is never closed by >")
            continue
        data = QUIZ_DATA.search(text, tag.end(), end)
        if data is None:
            problems.append(
                f"{where}: <ScenarioQuiz> has no data={{identifier}} this check can resolve; "
                "the quiz is unchecked"
            )
            continue
        variable = data.group(1)
        if variable not in imports:
            problems.append(
                f"{where}: <ScenarioQuiz data={{{variable}}}> has no ../../data/*.json import"
            )
            continue
        data_path = (path.parent / imports[variable]).resolve()
        try:
            quiz = json.loads(data_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            problems.append(f"{imports[variable]}: cannot read: {exc}")
            continue
        found, cues = check_quiz(quiz, data_path.name)
        problems += found
        warnings += cues
    return problems, warnings


def check_file(path: Path, require_draft: bool) -> tuple[list[str], list[str]]:
    """Return (problems, warnings) for one chapter file.

    Parameters
    ----------
    path : Path
        The chapter file, at ``src/content/<guide>/NN-slug.mdx``; relative paths are allowed.
    require_draft : bool
        When true, ``draft`` must be ``true``.

    Returns
    -------
    tuple of (list of str, list of str)
        Shape problems, and warnings.

    Raises
    ------
    ValueError
        If the file cannot be read or has no parseable front matter.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> d = Path(tmp.name) / "interview-loops"; d.mkdir()
    >>> f = d / "00-x.mdx"; _ = f.write_text("---\\ntitle: T\\n---\\n")
    >>> "missing front matter key: slug" in check_file(f, False)[0]
    True
    >>> tmp.cleanup()
    """
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    front, body, start = split_front_matter(text)
    body = blank_fences(body)
    problems = check_front_matter(front, path, require_draft)
    problems += check_anchors(front, body, start)
    problems += check_order(body, start)
    problems += check_grading(body)
    demo_problems, warnings = check_demos(path, body, start)
    return problems + demo_problems, warnings


def shaped_chapters(content: Path = CONTENT) -> list[tuple[Path, bool]]:
    """Return (chapter, draft required) for every chapter of every guide written to the shape.

    A guide is a folder under *content*, other than ``NOT_CHAPTERS`` and ``UNSHAPED``. Its
    chapters are its ``.md`` and ``.mdx`` files, subfolders included, except those under a name
    starting with ``_`` (the content collection's own exclusion). A chapter of a guide not in
    ``ACCEPTED`` must be ``draft: true``.

    Parameters
    ----------
    content : Path, optional
        The content root; defaults to this repository's ``src/content``.

    Returns
    -------
    list of (Path, bool)
        Each chapter, sorted, with whether it must be a draft.

    Raises
    ------
    ValueError
        If *content* is not a folder, a guide folder holds no chapter, or no guide is found.

    Examples
    --------
    >>> import tempfile
    >>> tmp = tempfile.TemporaryDirectory()
    >>> root = Path(tmp.name)
    >>> for name in ("evaluation/00-a.mdx", "working-with-ai/00-a.mdx", "new-guide/_x.mdx",
    ...              "new-guide/00-a.mdx", "frontmatter/authors.mdx"):
    ...     (root / name).parent.mkdir(exist_ok=True); _ = (root / name).write_text("")
    >>> [(p.relative_to(root).as_posix(), draft) for p, draft in shaped_chapters(root)]
    [('new-guide/00-a.mdx', True), ('working-with-ai/00-a.mdx', False)]
    >>> tmp.cleanup()
    """
    if not content.is_dir():
        raise ValueError(f"no content folder {content}")
    found: list[tuple[Path, bool]] = []
    for folder in sorted(p for p in content.iterdir() if p.is_dir()):
        if folder.name in NOT_CHAPTERS | UNSHAPED:
            continue
        files = sorted(
            p
            for p in folder.rglob("*")
            if p.suffix in {".md", ".mdx"}
            and p.is_file()
            and not any(part.startswith("_") for part in p.relative_to(folder).parts)
        )
        if not files:
            raise ValueError(f"guide folder {folder} holds no chapter")
        found += [(p, folder.name not in ACCEPTED) for p in files]
    if not found:
        raise ValueError(f"no guide folder with chapters under {content}")
    return found


def main(argv: list[str] | None = None) -> int:
    """Check the files named, or every shaped chapter; print problems and warnings.

    Every file is checked, even after one is unreadable, and a summary line closes the output.

    Parameters
    ----------
    argv : list of str, optional
        Command-line arguments; ``sys.argv[1:]`` when None.

    Returns
    -------
    int
        0 when every file passes (warnings allowed), 1 when one has a problem, 2 when one cannot
        be read or has no front matter, or the content folder has no chapters.

    Examples
    --------
    >>> import contextlib, io
    >>> with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    ...     code = main(["/nonexistent/00-x.mdx"])
    >>> code
    2
    """
    parser = argparse.ArgumentParser(description="Check chapters against the house shape.")
    parser.add_argument("files", nargs="*", type=Path, help="chapter .mdx files")
    parser.add_argument(
        "--all",
        action="store_true",
        help="check every chapter of every shaped guide; unaccepted guides must be drafts",
    )
    parser.add_argument(
        "--require-draft", action="store_true", help="fail unless each file has draft: true"
    )
    args = parser.parse_args(argv)
    if bool(args.files) == args.all:
        parser.error("name chapter files, or give --all (not both)")
    try:
        targets = shaped_chapters() if args.all else [(path, False) for path in args.files]
    except ValueError as exc:
        print(f"chapter-shape: {exc}", file=sys.stderr)
        return 2
    failed = 0
    unreadable = 0
    for path, draft in targets:
        label = path.relative_to(REPO) if path.is_relative_to(REPO) else path
        try:
            problems, warnings = check_file(path, args.require_draft or draft)
        except ValueError as exc:
            print(f"{label}: {exc}", file=sys.stderr)
            unreadable += 1
            continue
        for message in problems:
            print(f"{label}: {message}")
        for message in warnings:
            print(f"{label}: warning: {message}")
        failed += bool(problems)
    print(
        f"chapter-shape: {len(targets)} file(s) checked; {failed} with problems; "
        f"{unreadable} unreadable"
    )
    return 2 if unreadable else 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
