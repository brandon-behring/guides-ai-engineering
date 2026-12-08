"""Tests for check_chapter_shape.py: a valid chapter passes; each broken rule is reported.

Run: python3 -m unittest scripts.research.test_check_chapter_shape -v
"""

from __future__ import annotations

import doctest
import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_chapter_shape as ccs  # noqa: E402


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(ccs))
    return tests


REPO = Path(__file__).resolve().parents[2]

FRONT = """---
title: "Rules of the round"
slug: rules-of-the-round
part: 5
chapter: 2
description: "d"
freshness: literature-survey
volatility: feature-surface
last_verified: 2026-12-07
tags: [t]
sources: []
draft: true
mode: tutorial
target: transfer
ordering: problem-first
commitment: long-lived
paradigms: [default]
research_debt_addressed: |
  r
task_classes: [c]
provenance:
  ai_tools: ["x"]
  citation_backstop: manual
los:
  - { id: LOOP-2.1, bloom: explain, statement: "s", anchor: kinds-of-rule, threshold: true }
  - { id: LOOP-2.2, bloom: design, statement: "s", anchor: how-to-ask }
---
"""

BODY = """
import ScenarioQuiz from '../../components/ScenarioQuiz.tsx';
import quizData from '../../data/loops_quiz_demo.json';

<YouWillLearn prerequisites="none">
- one
</YouWillLearn>

## The round you misread

A scenario. Predict: what went wrong?

<Pitfall title="p">
text
</Pitfall>

## Kinds of rule
{/* anchor: kinds-of-rule */}

Text.

<ScenarioQuiz client:visible data={quizData} />

## How to ask
{/* anchor: how-to-ask */}

<Practice id="ask" difficulty={2}>
Q
<details><summary>One defensible answer</summary>
A
</details>
</Practice>

## How this is graded

- **Communication** *(weighted)*: a.
- **Technical Correctness**: b.
- **Trade-off Awareness**: c.
- **Evaluation Rigor**: d.

### Industry variation

- **Startups**: a.
- **Enterprise**: b.
- **Big tech**: c.

## Stretch: the next round
"""

QUIZ = {
    "name": "n",
    "note": "m",
    "items": [
        {
            "id": "a",
            "prompt": "p",
            "candidates": ["Ask the recruiter in writing", "Assume it is allowed today"],
            "correct": "Ask the recruiter in writing",
            "explanation": "e",
            "principle": "q",
        }
    ],
}


class ChapterShapeTest(unittest.TestCase):
    """Build a chapter in a temporary repo layout, break one rule, check the report."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.guide = root / "src" / "content" / "interview-loops"
        self.guide.mkdir(parents=True)
        (root / "src" / "data").mkdir()
        self.data = root / "src" / "data" / "loops_quiz_demo.json"
        self.write_quiz(QUIZ)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write_quiz(self, quiz: dict) -> None:
        self.data.write_text(json.dumps(quiz), encoding="utf-8")

    def check(
        self, text: str, name: str = "02-rules-of-the-round.mdx", draft: bool = True
    ) -> tuple[list[str], list[str]]:
        path = self.guide / name
        path.write_text(text, encoding="utf-8")
        return ccs.check_file(path, require_draft=draft)

    def assert_problem(self, text: str, fragment: str, **kwargs: Any) -> None:
        problems, _ = self.check(text, **kwargs)
        self.assertTrue(
            any(fragment in p for p in problems), f"no problem containing {fragment!r}: {problems}"
        )

    def test_valid_chapter_passes(self) -> None:
        self.assertEqual(self.check(FRONT + BODY), ([], []))

    def test_missing_key(self) -> None:
        self.assert_problem(
            FRONT.replace("mode: tutorial\n", "") + BODY, "missing front matter key: mode"
        )

    def test_wrong_part(self) -> None:
        self.assert_problem(
            FRONT.replace("part: 5", "part: 4") + BODY, "guide interview-loops is part 5"
        )

    def test_chapter_must_match_file_prefix(self) -> None:
        self.assert_problem(
            FRONT + BODY, "the file prefix says 03", name="03-rules-of-the-round.mdx"
        )

    def test_slug_must_be_kebab(self) -> None:
        self.assert_problem(
            FRONT.replace("slug: rules-of-the-round", "slug: Rules_Round") + BODY, "not kebab-case"
        )

    def test_require_draft(self) -> None:
        text = FRONT.replace("draft: true", "draft: false") + BODY
        self.assert_problem(text, "must be draft: true")
        self.assertEqual(self.check(text, draft=False), ([], []))

    def test_volatility_value(self) -> None:
        self.assert_problem(
            FRONT.replace("feature-surface", "volatile") + BODY, "volatility 'volatile'"
        )

    def test_los_id_prefix_and_chapter(self) -> None:
        self.assert_problem(
            FRONT.replace("LOOP-2.1", "WAI-2.1") + BODY, "does not match LOOP-2.<n>"
        )
        self.assert_problem(FRONT.replace("LOOP-2.2", "LOOP-3.2") + BODY, "'LOOP-3.2'")

    def test_schema_enums(self) -> None:
        self.assert_problem(FRONT.replace("bloom: design", "bloom: apply") + BODY, "bloom 'apply'")
        self.assert_problem(
            FRONT.replace("mode: tutorial", "mode: lecture") + BODY, "mode 'lecture'"
        )
        self.assert_problem(FRONT.replace("[default]", "[default, other]") + BODY, "paradigms")
        text = FRONT.replace('statement: "s", anchor: how-to-ask', "anchor: how-to-ask")
        self.assert_problem(text + BODY, "missing or empty 'statement'")

    def test_dangling_objective(self) -> None:
        text = FRONT + BODY.replace("{/* anchor: how-to-ask */}\n", "")
        self.assert_problem(text, "los anchor 'how-to-ask' has no")

    def test_orphan_marker(self) -> None:
        text = FRONT.replace("anchor: how-to-ask", "anchor: asking") + BODY
        self.assert_problem(text, "anchor marker 'how-to-ask' has no los[].anchor")

    def test_marker_on_heading_line(self) -> None:
        text = FRONT + BODY.replace(
            "## How to ask\n{/* anchor: how-to-ask */}", "## How to ask {/* anchor: how-to-ask */}"
        )
        self.assert_problem(text, "not on the heading")

    def test_marker_inline_in_a_paragraph(self) -> None:
        text = FRONT + BODY.replace(
            "## How to ask\n{/* anchor: how-to-ask */}",
            "## How to ask\n\nAsk. {/* anchor: how-to-ask */}",
        )
        self.assert_problem(text, "must be alone on the line directly below a ## heading")

    def test_duplicate_marker(self) -> None:
        text = FRONT + BODY.replace("Text.\n", "Text.\n\n## Again\n{/* anchor: kinds-of-rule */}\n")
        self.assert_problem(text, "repeats line")

    def test_order_pitfall_before_predict(self) -> None:
        text = FRONT + BODY.replace("A scenario. Predict: what went wrong?", "A scenario.")
        text = text.replace("Text.\n", "Text. Predict: the outcome?\n")
        self.assert_problem(text, "missing <Pitfall after the previous step")

    def test_missing_stretch(self) -> None:
        self.assert_problem(
            FRONT + BODY.replace("## Stretch: the next round", ""), "missing ## Stretch:"
        )

    def test_fenced_example_is_ignored(self) -> None:
        body = BODY.replace("## Stretch: the next round", "```mdx\n## Stretch: an example\n```")
        self.assert_problem(FRONT + body, "missing ## Stretch:")

    def test_grading_needs_all_four_dimensions(self) -> None:
        self.assert_problem(
            FRONT + BODY.replace("- **Evaluation Rigor**: d.\n", ""),
            "no bullet opens with **Evaluation Rigor**",
        )

    def test_exactly_one_weighted(self) -> None:
        text = FRONT + BODY.replace(
            "- **Technical Correctness**: b.", "- **Technical Correctness** *(weighted)*: b."
        )
        self.assert_problem(text, "2 bullets are marked weighted")

    def test_industry_variation_segment_count(self) -> None:
        self.assert_problem(FRONT + BODY.replace("- **Big tech**: c.\n", ""), "2 segments")

    def test_quiz_correct_must_be_a_candidate(self) -> None:
        quiz = json.loads(json.dumps(QUIZ))
        quiz["items"][0]["correct"] = "Something else"
        self.write_quiz(quiz)
        self.assert_problem(FRONT + BODY, "correct answer is not one of the candidates")

    def test_quiz_ids_and_candidates_unique(self) -> None:
        quiz = json.loads(json.dumps(QUIZ))
        quiz["items"].append(dict(quiz["items"][0]))
        quiz["items"][1]["candidates"] = ["Ask the recruiter in writing"] * 2
        self.write_quiz(quiz)
        problems, _ = self.check(FRONT + BODY)
        self.assertTrue(any("id repeats" in p for p in problems), problems)
        self.assertTrue(any("candidates repeat" in p for p in problems), problems)

    def test_correct_answer_longest_too_often(self) -> None:
        quiz = json.loads(json.dumps(QUIZ))
        base = quiz["items"][0]
        quiz["items"] = []
        for n in range(6):
            item = dict(base, id=f"i{n}")
            item["candidates"] = [f"Long correct answer number {n}", "Short", "Brief", "Terse"]
            item["correct"] = item["candidates"][0]
            quiz["items"].append(item)
        self.write_quiz(quiz)
        self.assert_problem(FRONT + BODY, "the correct answer is the longest candidate in 6 of 6")

    def test_correct_answer_longest_by_chance_passes(self) -> None:
        quiz = json.loads(json.dumps(QUIZ))
        base = quiz["items"][0]
        quiz["items"] = []
        for n in range(6):
            item = dict(base, id=f"i{n}")
            long_first = n < 2  # 2 of 6 longest: P(>=2) = 0.47 under chance
            item["candidates"] = ["A fairly long candidate answer", "Mid answer", "Short", "Tiny"]
            item["correct"] = item["candidates"][0 if long_first else 1]
            quiz["items"].append(item)
        self.write_quiz(quiz)
        problems, _ = self.check(FRONT + BODY)
        self.assertEqual(problems, [])

    def test_quiz_missing_import(self) -> None:
        text = FRONT + BODY.replace("import quizData from '../../data/loops_quiz_demo.json';\n", "")
        self.assert_problem(text, "has no ../../data/*.json import")

    def test_length_cue_is_a_warning_not_a_problem(self) -> None:
        quiz = json.loads(json.dumps(QUIZ))
        long = "Ask the recruiter in writing, and keep the answer with its date for the day"
        quiz["items"][0]["candidates"][0] = quiz["items"][0]["correct"] = long
        self.write_quiz(quiz)
        problems, warnings = self.check(FRONT + BODY)
        self.assertEqual(problems, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("length is a cue", warnings[0])

    def test_no_front_matter_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.check(BODY)

    def test_main_exit_codes(self) -> None:
        good = self.guide / "02-rules-of-the-round.mdx"
        good.write_text(FRONT + BODY, encoding="utf-8")
        bad = self.guide / "03-bad.mdx"
        bad.write_text(FRONT + BODY, encoding="utf-8")
        broken = self.guide / "04-broken.mdx"
        broken.write_text(BODY, encoding="utf-8")
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(io.StringIO()):
            self.assertEqual(ccs.main([str(good), "--require-draft"]), 0)
            self.assertEqual(ccs.main([str(bad)]), 1)
            self.assertEqual(ccs.main([str(broken)]), 2)

    # --- Wave 2 adversarial review (g13) -------------------------------------------------------

    def test_main_checks_every_file_after_an_unreadable_one(self) -> None:
        # g13-05, g13-20: main returned 2 at the first unreadable file and skipped the rest.
        broken = self.guide / "01-broken.mdx"
        broken.write_text(BODY, encoding="utf-8")
        bad = self.guide / "03-bad.mdx"
        bad.write_text(FRONT + BODY, encoding="utf-8")  # chapter 2 in a 03- file
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = ccs.main([str(broken), str(bad)])
        self.assertEqual(code, 2)
        self.assertIn("no front matter", err.getvalue())
        self.assertIn("the file prefix says 03", out.getvalue())
        self.assertIn("2 file(s) checked; 1 with problems; 1 unreadable", out.getvalue())

    def test_main_needs_files_or_all(self) -> None:
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            ccs.main([])
        self.assertEqual(ctx.exception.code, 2)

    def test_relative_path_inside_the_guide_folder(self) -> None:
        # g13-08: path.parent.name of a bare file name is "", so the guide was unknown.
        (self.guide / "02-rules-of-the-round.mdx").write_text(FRONT + BODY, encoding="utf-8")
        here = os.getcwd()
        os.chdir(self.guide)
        try:
            self.assertEqual(ccs.check_file(Path("02-rules-of-the-round.mdx"), True), ([], []))
        finally:
            os.chdir(here)

    def test_empty_paradigms(self) -> None:
        # g13-08: all() of an empty list is true, so paradigms: [] passed.
        self.assert_problem(FRONT.replace("[default]", "[]") + BODY, "must be a non-empty list")

    def test_list_values_are_reported_not_a_crash(self) -> None:
        # g13-17, g13-27: a list where a string belongs raised TypeError (unhashable).
        for old, new, fragment in (
            ("mode: tutorial", "mode: [tutorial]", "mode ['tutorial'] not in"),
            ("volatility: feature-surface", "volatility: [x]", "volatility ['x'] not in"),
            ("bloom: design", "bloom: [design]", "bloom ['design'] not in"),
            ("[default]", "[[default]]", "paradigms [['default']]"),
            ("anchor: how-to-ask", "anchor: [how-to-ask]", "missing or empty 'anchor'"),
        ):
            with self.subTest(new=new):
                self.assert_problem(FRONT.replace(old, new) + BODY, fragment)

    def test_bools_are_not_numbers(self) -> None:
        # g13-27: bool subclasses int, so part: true passed as part 1 and chapter: false as 0.
        guide = self.guide.parent / "evaluation"
        guide.mkdir()
        path = guide / "00-x.mdx"
        path.write_text(
            FRONT.replace("part: 5", "part: true").replace("chapter: 2", "chapter: false") + BODY,
            encoding="utf-8",
        )
        problems, _ = ccs.check_file(path, require_draft=True)
        self.assertTrue(any(p.startswith("part is True") for p in problems), problems)
        self.assertTrue(any(p.startswith("chapter is False") for p in problems), problems)

    def test_chapter_with_regex_characters(self) -> None:
        # g13-27: the chapter was put into the LOS-id regex unescaped; "[" raised re.error.
        self.assert_problem(FRONT.replace("chapter: 2", 'chapter: "["') + BODY, "chapter is '['")

    def test_duplicate_los_ids_and_anchors(self) -> None:
        # g13-04: a repeated id passed, a shared anchor collapsed into one, and a row with no
        # anchor produced "los anchor None has no {/* anchor: None */} marker".
        repeated = FRONT.replace("LOOP-2.2", "LOOP-2.1")
        self.assert_problem(repeated + BODY, "los id 'LOOP-2.1' repeats")
        shared = FRONT.replace("anchor: how-to-ask", "anchor: kinds-of-rule")
        shared_body = BODY.replace("{/* anchor: how-to-ask */}\n", "")
        self.assert_problem(shared + shared_body, "'kinds-of-rule' is declared by 2 objectives")
        problems, _ = self.check(FRONT.replace(", anchor: how-to-ask", "") + BODY)
        self.assertFalse(any("None" in p for p in problems), problems)

    def test_empty_front_matter_is_not_read_from_the_body(self) -> None:
        # g13-15, g13-29: "---" then "---" read on to the next "---" in the body as YAML.
        with self.assertRaisesRegex(ValueError, "must be a mapping"):
            self.check("---\n---\n" + FRONT.removeprefix("---\n") + BODY)

    def test_fence_closes_only_on_its_own_marker(self) -> None:
        # g13-23, g13-24: any ``` or ~~~ line toggled one flag, so an inner fence of another
        # kind closed the block and the example inside was read as shape.
        for fence in (("```", "~~~"), ("````", "```")):
            outer, inner = fence
            example = f"{outer}mdx\n{inner}\n## Stretch: an example\n{inner}\n{outer}"
            with self.subTest(outer=outer):
                self.assert_problem(
                    FRONT + BODY.replace("## Stretch: the next round", example),
                    "missing ## Stretch:",
                )
        inline = BODY.replace("Text.\n", "```code``` at the start of a line.\n")
        self.assertEqual(self.check(FRONT + inline), ([], []))

    def test_predict_in_an_objective_or_unpredictable_does_not_count(self) -> None:
        # g13-19, g13-25: "predict" anywhere after <YouWillLearn passed step 2.
        no_prompt = BODY.replace("A scenario. Predict: what went wrong?", "A scenario.")
        for case, body in (
            ("objective", no_prompt.replace("- one", "- predict which rule applies")),
            ("unpredictable", no_prompt.replace("A scenario.", "The outcome was unpredictable.")),
        ):
            with self.subTest(case=case):
                self.assert_problem(FRONT + body, "missing a Predict prompt")
        comma_form = BODY.replace("Predict: what", "Predict, before reading on: what")
        self.assertEqual(self.check(FRONT + comma_form), ([], []))

    def test_unweighted_is_not_a_weighted_mark(self) -> None:
        # g13-22, g13-30: any bullet containing "weighted" counted, "unweighted" included.
        text = FRONT + BODY.replace(
            "- **Communication** *(weighted)*: a.", "- **Communication**: unweighted mean, a."
        )
        self.assert_problem(text, "0 bullets are marked weighted")
        canon = BODY.replace("*(weighted)*: a.", "— this chapter's weighted dimension: a.")
        self.assertEqual(self.check(FRONT + canon), ([], []))

    def test_missing_grading_heading_is_one_message(self) -> None:
        # g13-22: a missing heading also gave four "no bullet" lines and a weighted count.
        problems, _ = self.check(FRONT + BODY.replace("## How this is graded\n", ""))
        self.assertEqual([p for p in problems if "How this is graded" in p], [
            "missing ## How this is graded (step 8 of the chapter shape)"
        ])

    def test_quiz_tag_over_several_lines_is_checked(self) -> None:
        # g13-21, g13-34: the tag was matched line by line, so a split tag skipped the quiz.
        quiz = json.loads(json.dumps(QUIZ))
        quiz["items"][0]["correct"] = "Something else"
        self.write_quiz(quiz)
        for tag in (
            "<ScenarioQuiz\n  client:visible\n  data={quizData}\n/>",
            "<ScenarioQuiz client:visible data={ quizData } />",
        ):
            with self.subTest(tag=tag):
                body = BODY.replace("<ScenarioQuiz client:visible data={quizData} />", tag)
                self.assert_problem(FRONT + body, "correct answer is not one of the candidates")

    def test_unresolvable_quiz_tag_is_a_problem(self) -> None:
        # g13-34: data={quiz.items} matched nothing, and nothing said the quiz was unchecked.
        body = BODY.replace("data={quizData}", "data={quizData.items}")
        self.assert_problem(FRONT + body, "line 49: <ScenarioQuiz> has no data={identifier}")

    def test_quiz_data_in_a_subfolder(self) -> None:
        # g13-21: the import pattern refused a path below src/data/.
        sub = self.data.parent / "loops"
        sub.mkdir()
        quiz = json.loads(json.dumps(QUIZ))
        quiz["items"][0]["correct"] = "Something else"
        (sub / "quiz.json").write_text(json.dumps(quiz), encoding="utf-8")
        body = BODY.replace("../../data/loops_quiz_demo.json", "../../data/loops/quiz.json")
        self.assert_problem(FRONT + body, "quiz.json item 'a': correct answer is not one")

    def test_correct_answer_shortest_too_often_is_a_warning(self) -> None:
        # g13-03: the length test was one-sided; always-shortest is a cue too.
        quiz = json.loads(json.dumps(QUIZ))
        base = quiz["items"][0]
        quiz["items"] = []
        for n in range(6):
            item = dict(base, id=f"i{n}")
            item["candidates"] = [f"No {n}", "A longer answer", "Another longer one", "Third one"]
            item["correct"] = item["candidates"][0]
            quiz["items"].append(item)
        self.write_quiz(quiz)
        problems, warnings = self.check(FRONT + BODY)
        self.assertEqual(problems, [])
        self.assertTrue(any("shortest candidate in 6 of 6" in w for w in warnings), warnings)


class HousekeepingTest(unittest.TestCase):
    """The checker's own tables and examples stay in step with the repository."""

    def test_doctests_leave_no_temporary_files(self) -> None:
        # g13-01: check_file's example called tempfile.mkdtemp() and never removed the folder.
        with tempfile.TemporaryDirectory() as scratch:
            old, tempfile.tempdir = tempfile.tempdir, scratch
            try:
                with redirect_stdout(io.StringIO()):
                    result = doctest.testmod(ccs)
            finally:
                tempfile.tempdir = old
            self.assertEqual(result.failed, 0)
            self.assertEqual(list(Path(scratch).iterdir()), [])

    def test_enums_match_the_content_schema(self) -> None:
        # g13-13: ENUMS, PARADIGMS and BLOOM copy src/content.config.ts; a drift would make the
        # check disagree with the build.
        schema = (REPO / "src" / "content.config.ts").read_text(encoding="utf-8")
        expected = {**ccs.ENUMS, "paradigms": ccs.PARADIGMS, "bloom": ccs.BLOOM}
        for key, allowed in expected.items():
            with self.subTest(key=key):
                found = re.search(
                    rf"\b{key}\s*:\s*z\s*(?:\.array\(\s*z\s*)?\.enum\(\s*\[(.*?)\]", schema, re.S
                )
                self.assertIsNotNone(found, f"{key} enum not found in content.config.ts")
                self.assertEqual(set(re.findall(r"'([^']+)'", found.group(1))), set(allowed))

    def test_shaped_chapters_require_drafts_outside_accepted_guides(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("working-with-ai/00-a.mdx", "agent-engineering/00-a.mdx"):
                (root / name).parent.mkdir()
                (root / name).write_text("", encoding="utf-8")
            (root / "llm-foundations").mkdir()
            with self.assertRaisesRegex(ValueError, "llm-foundations holds no chapter"):
                ccs.shaped_chapters(root)
            (root / "llm-foundations").rmdir()
            found = {p.parent.name: draft for p, draft in ccs.shaped_chapters(root)}
        self.assertEqual(found, {"working-with-ai": False, "agent-engineering": True})


class LiveChaptersTest(unittest.TestCase):
    """The guides written to CLAUDE.md's shape pass: real chapters, not fixtures."""

    def test_shaped_guides_pass(self) -> None:
        # g13-12, g13-35: the list left out interview-loops, and a guide with no chapter (or a
        # copy of this file outside the repository) passed with nothing checked.
        chapters = ccs.shaped_chapters()
        guides = {path.parent.name for path, _ in chapters}
        self.assertLessEqual({"llm-app-engineering", "interview-loops"}, guides)
        for path, draft in chapters:
            with self.subTest(chapter=f"{path.parent.name}/{path.name}"):
                problems, _ = ccs.check_file(path, require_draft=draft)
                self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
