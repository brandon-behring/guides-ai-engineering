#!/usr/bin/env python3
"""Check a chapter against the house shape (CLAUDE.md, "Chapter shape" and "Frontmatter").

Writers cannot run the site build, so this check gives them, on their own file, the parts of the
build's ``validate`` step and the house rules that a single file decides:

- **Frontmatter:** it parses; every required key is present; ``part`` matches the guide;
  ``chapter`` matches the ``NN-`` file prefix; ``slug`` is kebab-case; ``freshness`` and
  ``volatility`` are allowed values; every LOS id has the guide's prefix and the chapter number;
  ``draft`` is ``true`` when ``--require-draft`` is given.
- **LOS and anchors:** the set of ``los[].anchor`` slugs equals the set of
  ``{/* anchor: slug */}`` markers in the body (validate check #9), and each marker sits alone on
  the line directly below a ``##`` heading.
- **Section order:** ``<YouWillLearn``, a "Predict" prompt, ``<Pitfall``, the first anchored
  section, a ``client:visible`` island, ``<Practice`` with its "One defensible answer" summary,
  ``## How this is graded``, ``### Industry variation`` and ``## Stretch:`` appear in that order.
- **Grading:** the grading section has one bullet per rubric dimension (all four) and marks
  exactly one as weighted; ``Industry variation`` has three or four segment bullets.
- **Authored demo:** a ``ScenarioQuiz`` data file has a name, a note and items; each item has a
  unique id, a prompt, distinct candidates, a correct answer that is one of them, an explanation
  and a principle. A correct answer much longer than the others is reported as a warning, since
  length becomes the cue.

Fenced code blocks are ignored, so an example of the shape inside one is not read as the shape.

Usage::

    python3 scripts/research/check_chapter_shape.py FILE.mdx [FILE.mdx ...] [--require-draft]

Exit 0 when every file passes (warnings allowed), 1 when one has a problem, 2 on unreadable input.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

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
FRONT_MATTER = re.compile(r"\A﻿?---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
ANCHOR = re.compile(r"\{\s*/\*\s*anchor:\s*([^\s*]+)\s*\*/\s*\}")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FENCE = re.compile(r"^\s*(```|~~~)")
JSON_IMPORT = re.compile(r"""^import\s+(\w+)\s+from\s+['"](\.\./\.\./data/[\w.-]+\.json)['"]""")
QUIZ_USE = re.compile(r"<ScenarioQuiz\b[^>]*\bdata=\{(\w+)\}")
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
        If the file has no front matter fence, or the front matter is not a YAML mapping.

    Examples
    --------
    >>> fm, body, start = split_front_matter("---\\ntitle: T\\n---\\n# H\\n")
    >>> fm["title"], body, start
    ('T', ['# H'], 4)
    """
    match = FRONT_MATTER.match(text)
    if not match:
        raise ValueError("no front matter: the file must open with a --- fenced YAML block")
    try:
        front = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise ValueError(f"front matter does not parse: {exc}") from exc
    if not isinstance(front, dict):
        raise ValueError(f"front matter must be a mapping, got {type(front).__name__}")
    start = text[: match.end()].count("\n") + 1
    return front, text[match.end() :].splitlines(), start


def blank_fences(lines: list[str]) -> list[str]:
    """Return the lines with every fenced code block blanked, keeping line numbers.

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
    """
    out: list[str] = []
    inside = False
    for line in lines:
        if FENCE.match(line):
            inside = not inside
            out.append("")
        else:
            out.append("" if inside else line)
    return out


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
    guide = path.parent.name
    if guide not in GUIDE_PARTS:
        return problems + [f"unknown guide folder {guide!r}; expected one of {sorted(GUIDE_PARTS)}"]
    part, prefix = GUIDE_PARTS[guide]
    if "part" in front and front["part"] != part:
        problems.append(f"part is {front['part']!r}; guide {guide} is part {part}")
    number = re.match(r"^(\d+)-", path.name)
    if not number:
        problems.append(f"file name {path.name!r} has no NN- chapter prefix")
    elif "chapter" in front and front["chapter"] != int(number.group(1)):
        problems.append(f"chapter is {front['chapter']!r}; the file prefix says {number.group(1)}")
    if "slug" in front and not (isinstance(front["slug"], str) and KEBAB.match(front["slug"])):
        problems.append(f"slug {front['slug']!r} is not kebab-case")
    if "freshness" in front and front["freshness"] not in FRESHNESS:
        problems.append(f"freshness {front['freshness']!r} not in {sorted(FRESHNESS)}")
    if "volatility" in front and front["volatility"] not in VOLATILITY:
        problems.append(f"volatility {front['volatility']!r} not in {sorted(VOLATILITY)}")
    for key, allowed in ENUMS.items():
        if key in front and front[key] not in allowed:
            problems.append(f"{key} {front[key]!r} not in {sorted(allowed)}")
    paradigms = front.get("paradigms")
    if "paradigms" in front and not (
        isinstance(paradigms, list) and all(x in PARADIGMS for x in paradigms)
    ):
        problems.append(f"paradigms {paradigms!r} must be a list drawn from {sorted(PARADIGMS)}")
    if require_draft and front.get("draft") is not True:
        problems.append(f"draft is {front.get('draft')!r}; a new chapter must be draft: true")
    los = front.get("los")
    if "los" in front and not (isinstance(los, list) and los):
        problems.append("los must be a non-empty list")
    elif isinstance(los, list):
        chapter = front.get("chapter")
        pattern = re.compile(rf"^{prefix}-{chapter}\.\d+$")
        for row in los:
            row_id = row.get("id") if isinstance(row, dict) else None
            if not (isinstance(row_id, str) and pattern.match(row_id)):
                problems.append(f"los id {row_id!r} does not match {prefix}-{chapter}.<n>")
            if not isinstance(row, dict):
                continue
            if row.get("bloom") not in BLOOM:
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
        Dangling objectives, orphan markers, duplicate markers, and markers not alone on the line
        directly below a ``##`` heading.

    Examples
    --------
    >>> check_anchors({"los": [{"anchor": "a"}]}, ["## A", "{/* anchor: a */}"], 1)
    []
    >>> check_anchors({"los": [{"anchor": "a"}]}, ["## A {/* anchor: a */}"], 1)[0]
    'line 1: anchor marker must be alone on the line below a ## heading, not on the heading'
    """
    problems: list[str] = []
    los = front.get("los")
    rows: list[Any] = los if isinstance(los, list) else []
    declared = {row.get("anchor") for row in rows if isinstance(row, dict)}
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


def first_line(body: list[str], test: Any, after: int = -1) -> int | None:
    """Return the index of the first body line after ``after`` for which ``test`` holds.

    Examples
    --------
    >>> first_line(["a", "b", "a"], lambda s: s == "a", after=0)
    2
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
        A message for each marker that is missing or comes before the one it must follow.

    Examples
    --------
    >>> check_order(["## How this is graded"], 1)[0]
    'missing <YouWillLearn (step 1 of the chapter shape)'
    """
    steps = [
        ("<YouWillLearn", lambda s: s.lstrip().startswith("<YouWillLearn")),
        ("a Predict prompt", lambda s: "predict" in s.lower()),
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
    return problems


def section(body: list[str], heading: str, stop: tuple[str, ...]) -> list[str]:
    """Return the lines under ``heading`` up to the first line that starts with a ``stop`` prefix.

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
        Missing dimensions, a weighted mark on other than exactly one bullet, and an Industry
        variation list that is not three or four segments.

    Examples
    --------
    >>> lines = ["## How this is graded"] + [f"- **{d}**" for d in DIMENSIONS]
    >>> check_grading(lines)[0]
    'How this is graded: 0 bullets are marked weighted; exactly one must be'
    """
    problems: list[str] = []
    grading = section(body, "## How this is graded", ("## ", "### "))
    bullets = [line for line in grading if line.startswith("- ")]
    for dimension in DIMENSIONS:
        if not any(line.startswith(f"- **{dimension}**") for line in bullets):
            problems.append(f"How this is graded: no bullet opens with **{dimension}**")
    weighted = sum("weighted" in line.lower() for line in bullets)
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

    Each trial is one quiz item; its success is "the correct answer is the strict longest", with
    probability ``1 / len(candidates)`` if lengths carried no information. The count is
    Poisson-binomial; this sums its upper tail by dynamic programming.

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
        Shape problems, and length-cue warnings.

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
    tail = longest_tail([1 / len(i["candidates"]) for i in scored], longest)
    if scored and tail < LONGEST_ALPHA:
        problems.append(
            f"{name}: the correct answer is the longest candidate in {longest} of {len(scored)} "
            f"items; chance would give that or more with probability {tail:.3f} "
            f"(< {LONGEST_ALPHA}). Length is a cue: shorten correct answers or lengthen others"
        )
    return problems, warnings


def check_demos(path: Path, body: list[str]) -> tuple[list[str], list[str]]:
    """Return (problems, warnings) for the ``ScenarioQuiz`` data files the chapter renders.

    Examples
    --------
    >>> check_demos(Path("x.mdx"), ["no quiz here"])
    ([], [])
    """
    imports = {}
    for line in body:
        match = JSON_IMPORT.match(line)
        if match:
            imports[match.group(1)] = match.group(2)
    problems: list[str] = []
    warnings: list[str] = []
    for line in body:
        for match in QUIZ_USE.finditer(line):
            variable = match.group(1)
            if variable not in imports:
                problems.append(
                    f"<ScenarioQuiz data={{{variable}}}> has no ../../data/*.json import"
                )
                continue
            data_path = (path.parent / imports[variable]).resolve()
            try:
                data = json.loads(data_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                problems.append(f"{imports[variable]}: cannot read: {exc}")
                continue
            found, cues = check_quiz(data, data_path.name)
            problems += found
            warnings += cues
    return problems, warnings


def check_file(path: Path, require_draft: bool) -> tuple[list[str], list[str]]:
    """Return (problems, warnings) for one chapter file.

    Raises
    ------
    ValueError
        If the file cannot be read or has no parseable front matter.

    Examples
    --------
    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp()) / "interview-loops"; d.mkdir()
    >>> f = d / "00-x.mdx"; _ = f.write_text("---\\ntitle: T\\n---\\n")
    >>> "missing front matter key: slug" in check_file(f, False)[0]
    True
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
    demo_problems, warnings = check_demos(path, body)
    return problems + demo_problems, warnings


def main(argv: list[str] | None = None) -> int:
    """Check each file named; print problems and warnings; return the exit code."""
    parser = argparse.ArgumentParser(description="Check chapters against the house shape.")
    parser.add_argument("files", nargs="+", type=Path, help="chapter .mdx files")
    parser.add_argument(
        "--require-draft", action="store_true", help="fail unless each file has draft: true"
    )
    args = parser.parse_args(argv)
    failed = False
    for path in args.files:
        try:
            problems, warnings = check_file(path, args.require_draft)
        except ValueError as exc:
            print(f"{path}: {exc}", file=sys.stderr)
            return 2
        for message in problems:
            print(f"{path}: {message}")
        for message in warnings:
            print(f"{path}: warning: {message}")
        failed = failed or bool(problems)
    count = len(args.files)
    print(f"chapter-shape: {count} file(s) checked; {'problems found' if failed else 'all pass'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
