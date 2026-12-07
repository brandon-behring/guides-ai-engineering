"""Tests for check_chapter_shape.py: a valid chapter passes; each broken rule is reported.

Run: python3 -m unittest scripts.research.test_check_chapter_shape -v
"""

from __future__ import annotations

import doctest
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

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

    def check(self, text: str, name: str = "02-rules-of-the-round.mdx", draft: bool = True):
        path = self.guide / name
        path.write_text(text, encoding="utf-8")
        return ccs.check_file(path, require_draft=draft)

    def assert_problem(self, text: str, fragment: str, **kwargs) -> None:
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
        text = text.replace("Text.\n", "Text. Predict the outcome.\n")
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


class LiveChaptersTest(unittest.TestCase):
    """The guides written to CLAUDE.md's shape pass: real chapters, not fixtures."""

    def test_shaped_guides_pass(self) -> None:
        for guide in ("llm-app-engineering", "production-ai-systems", "working-with-ai"):
            for path in sorted((REPO / "src" / "content" / guide).glob("*.mdx")):
                with self.subTest(chapter=f"{guide}/{path.name}"):
                    problems, _ = ccs.check_file(path, require_draft=False)
                    self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
