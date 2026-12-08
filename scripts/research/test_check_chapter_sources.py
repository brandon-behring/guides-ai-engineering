"""Tests for check_chapter_sources.py. Run: python3 -m unittest discover -s scripts/research -v"""

from __future__ import annotations

import contextlib
import doctest
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_chapter_sources as ccs  # noqa: E402


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(ccs))
    return tests


CHAPTER = """---
title: "x"
sources:
  - { tier: T1, url: "https://in.example/a", label: "A" }
  - { tier: T2, url: "https://out.example/b", label: "B" }
---

import DatedCallout from '../../components/DatedCallout.astro';

<DatedCallout asOf="2026-11-02" source="C" href="https://in.example/a">
in the ledger
</DatedCallout>

<DatedCallout asOf="2026-11-02" source="D"
  href="https://out.example/d">
not in it
</DatedCallout>
"""


def callout(attrs: str, body: str = "x") -> str:
    """Return a chapter holding one callout with *attrs* and *body*, and no front matter."""
    return f"<DatedCallout asOf='2026-11-02' {attrs}>\n{body}\n</DatedCallout>\n"


class CheckTests(unittest.TestCase):
    def check_one(
        self, text: str, ledger: str = "https://in.example/a", name: str = "01.mdx"
    ) -> list[str]:
        """Return the problems check() reports for one chapter *text* against one ledger URL."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content" / "g" / name).parent.mkdir(parents=True)
            (root / "content" / "g" / name).write_text(text, encoding="utf-8")
            (root / "ledger.yml").write_text(f"entries:\n- {{source_url: '{ledger}'}}\n")
            return ccs.check(["g"], [root / "ledger.yml"], root / "content")

    def test_reports_each_unledgered_url_with_its_line(self) -> None:
        problems = self.check_one(CHAPTER)
        self.assertEqual(len(problems), 2)
        self.assertTrue(
            problems[0].endswith(":5: sources cites https://out.example/b, which is in no ledger")
        )
        self.assertTrue(
            problems[1].endswith(
                ":15: DatedCallout cites https://out.example/d, which is in no ledger"
            )
        )

    def test_front_matter_with_bom_crlf_or_trailing_spaces_is_read(self) -> None:
        # g4.7: each of these once matched no front matter, so its sources went unchecked.
        for front in (
            "\ufeff---\ntitle: x\nsources:\n  - {url: 'https://out.example/b'}\n---\n",
            "---\r\ntitle: x\r\nsources:\r\n  - {url: 'https://out.example/b'}\r\n---\r\n",
            "--- \ntitle: x\nsources:\n  - {url: 'https://out.example/b'}\n---  \n",
        ):
            with self.subTest(front=front):
                found, problems = ccs.cited_urls(front + "body\n")
                self.assertEqual(found, [(4, "sources", "https://out.example/b")])
                self.assertEqual(problems, [])

    def test_unreadable_front_matter_is_a_problem(self) -> None:
        cases = {
            "---\ntitle: x\nsources:\n  - {url: 'https://a'}\n": "no closing --- line",
            "---\ntitle: [x\n---\n": "not valid YAML",
            "---\n- a\n- b\n---\n": "not a mapping",
            "---\nsources: https://a\n---\n": "sources: is not a list",
            "---\nsources:\n  - {label: A}\n---\n": "sources row 1 has no url",
        }
        for text, message in cases.items():
            with self.subTest(text=text):
                (problem,) = self.check_one(text)
                self.assertIn(message, problem)

    def test_every_href_form_is_read(self) -> None:
        # g4.8: single quotes, {"..."}, spaces around =, and a > inside an earlier attribute.
        for attrs in (
            "href='https://out.example/d'",
            'href={"https://out.example/d"}',
            "href={'https://out.example/d'}",
            'href = "https://out.example/d"',
            'source="a > b" href="https://out.example/d"',
            'accessed\n  href="https://out.example/d" reminder="source"',
        ):
            with self.subTest(attrs=attrs):
                (problem,) = self.check_one(callout(attrs))
                self.assertRegex(problem, r":\d+: DatedCallout cites https://out.example/d, ")

    def test_callout_href_that_cannot_be_read_is_a_problem(self) -> None:
        cases = {
            callout('source="C"'): "has 0 href attributes",
            callout('href="https://in.example/a" href="https://in.example/a"'): "has 2 href",
            callout("href={url}"): "href={url} is not a string literal",
            callout('href="http://in.example/a"'): "is not an https URL",
            callout("{...props}"): "attributes do not parse",
            "<DatedCallout href='https://in.example/a'>\nno end\n": "never closed",
            "<DatedCallout href='https://in.example/a'\n": "never ends with >",
        }
        for text, message in cases.items():
            with self.subTest(text=text):
                problems = self.check_one(text)
                self.assertTrue(any(message in p for p in problems), problems)

    def test_every_url_in_a_callout_body_is_checked(self) -> None:
        # g4.9: only untitled inline links were read; each of these went unchecked.
        bodies = {
            '[t](https://out.example/1 "a title")': "https://out.example/1",
            "[t](<https://out.example/2>)": "https://out.example/2",
            "see <https://out.example/3>.": "https://out.example/3",
            '<a href="https://out.example/4">t</a>': "https://out.example/4",
            "bare https://out.example/5, then text": "https://out.example/5",
            "[t](https://out.example/W_(x))": "https://out.example/W_(x)",
        }
        for body, url in bodies.items():
            with self.subTest(body=body):
                (problem,) = self.check_one(callout("href='https://in.example/a'", body))
                self.assertIn(f":2: callout link cites {url}, which is in no ledger", problem)

    def test_a_url_that_prefixes_another_gets_its_own_line(self) -> None:
        # g4.14: the line was the first one containing the URL as a substring.
        text = (
            "---\nsources:\n  - {url: 'https://a.example/x/y'}\n  - {url: 'https://a.example/x'}\n"
            "---\n"
        )
        found, _ = ccs.cited_urls(text)
        self.assertEqual(
            found,
            [(3, "sources", "https://a.example/x/y"), (4, "sources", "https://a.example/x")],
        )

    def test_md_files_and_subfolders_are_checked(self) -> None:
        # g4.13: only top-level *.mdx files were read.
        for name in ("02.md", "sub/03.mdx"):
            with self.subTest(name=name):
                (problem,) = self.check_one(callout("href='https://out.example/d'"), name=name)
                self.assertIn(name, problem)

    def test_main_works_from_any_directory_and_reports_bad_ledgers(self) -> None:
        # g4.10: paths were relative to the working directory, and a ledger entry without
        # source_url raised KeyError with a traceback.
        here = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            try:
                out, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    good = ccs.main(["--guide", "working-with-ai"])
                    Path("bad.yml").write_text("entries:\n- {url: 'https://a'}\n")
                    bad = ccs.main(["--guide", "working-with-ai", "--ledger", "bad.yml"])
            finally:
                os.chdir(here)
        self.assertEqual((good, bad), (0, 2), out.getvalue())
        self.assertIn("entries[0] has no source_url", err.getvalue())

    def test_callouts_shown_as_code_or_commented_out_are_not_callouts(self) -> None:
        # codex#16 / gemini#8: an example in a fence was read as a callout without an href.
        text = (
            'Write `<DatedCallout href="https://out.example/1">` like this:\n\n'
            "```mdx\n<DatedCallout asOf='x' source='y'>\nbody\n</DatedCallout>\n```\n\n"
            "~~~~\n<DatedCallout>\n~~~~\n\n"
            '{/* <DatedCallout href="https://out.example/2">old</DatedCallout> */}\n\n'
            + callout("href='https://in.example/a'")
        )
        self.assertEqual(self.check_one(text), [])

    def test_an_example_inside_a_callout_does_not_close_it(self) -> None:
        body = "x\n```\n</DatedCallout>\n```\nthen [l](https://out.example/after)"
        (problem,) = self.check_one(callout("href='https://in.example/a'", body))
        self.assertIn("callout link cites https://out.example/after", problem)

    def test_reference_links_in_a_callout_are_resolved(self) -> None:
        # codex#16 / gemini#8: [text][ref] with its definition below the callout went unchecked.
        body = "see [the docs][Ref One], [ref two][] and [Ref Three]."
        text = (
            callout("href='https://in.example/a'", body)
            + "\n[ref one]: https://out.example/1\n[REF TWO]: <https://out.example/2>\n"
            "[ref three]: https://out.example/3 'title'\n"
        )
        problems = self.check_one(text)
        self.assertEqual(
            [p.split(": ", 1)[1] for p in problems],
            [
                f"callout link cites https://out.example/{n}, which is in no ledger"
                for n in (1, 2, 3)
            ],
        )

    def test_main_exit_codes_and_several_ledgers(self) -> None:
        # gemini#16 / gemini#10: 0 clean, 1 on a problem, 2 on bad input such as a guide folder
        # that does not exist (it was 1, "no chapters found").
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.yml").write_text("entries:\n- {source_url: 'https://in.example/a'}\n")
            (root / "b.yml").write_text("entries:\n- {source_url: 'https://out.example/b'}\n")
            (root / "content" / "g").mkdir(parents=True)
            (root / "content" / "g" / "01.mdx").write_text(
                "---\nsources:\n  - {url: 'https://in.example/a'}\n"
                "  - {url: 'https://out.example/b'}\n---\n"
            )
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                with mock.patch.object(ccs, "CONTENT", root / "content"):
                    both = ccs.main(
                        ["--ledger", str(root / "a.yml"), "--ledger", str(root / "b.yml")]
                    )
                    one = ccs.main(["--ledger", str(root / "a.yml")])
                    missing = ccs.main(["--guide", "nope", "--ledger", str(root / "a.yml")])
        self.assertEqual((both, one, missing), (0, 1, 2))
        self.assertIn("sources cites https://out.example/b, which is in no ledger", out.getvalue())

    def test_the_repository_passes_for_every_guide(self) -> None:
        guides = sorted(
            p.name for p in ccs.CONTENT.iterdir() if p.is_dir() and p.name != "frontmatter"
        )
        self.assertGreaterEqual(len(guides), 5)
        self.assertEqual(ccs.check(guides, None), [])

    def test_every_guide_folder_has_a_dossier_whose_ledger_exists(self) -> None:
        guides = [p.name for p in ccs.CONTENT.iterdir() if p.is_dir() and p.name != "frontmatter"]
        for guide in guides:
            with self.subTest(guide=guide):
                (ledger,) = ccs.guide_ledgers(guide)
                self.assertTrue(ledger.is_file(), ledger)

    def test_a_url_only_another_guides_ledger_holds_is_reported(self) -> None:
        # g13-26: the default was the union of every dossier's ledger, so a chapter passed on a
        # URL that only another guide's dossier held. Each guide now checks its own ledger.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ledgers = (("dossier_a", "https://a.example"), ("dossier_b", "https://b.example"))
            for dossier, url in ledgers:
                (root / "research" / dossier).mkdir(parents=True)
                (root / "research" / dossier / "evidence_ledger.yml").write_text(
                    f"entries:\n- {{source_url: '{url}'}}\n"
                )
            for guide, url in (("ga", "https://a.example"), ("gb", "https://a.example")):
                (root / "content" / guide).mkdir(parents=True)
                (root / "content" / guide / "01.mdx").write_text(
                    f"---\nsources:\n  - {{url: '{url}'}}\n---\n"
                )
            dossiers = {"ga": "dossier_a", "gb": "dossier_b"}
            with mock.patch.object(ccs, "GUIDE_DOSSIERS", dossiers):
                problems = ccs.check(["ga", "gb"], None, root / "content", root / "research")
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("gb/01.mdx:3: sources cites https://a.example, which is not in", problems[0])
        self.assertIn("dossier_b/evidence_ledger.yml", problems[0])

    def test_a_guide_without_a_dossier_or_ledger_exits_2(self) -> None:
        # g13-32: a missing ledger was an empty glob, not an error.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content" / "g").mkdir(parents=True)
            (root / "content" / "g" / "01.mdx").write_text("---\nsources: []\n---\n")
            err = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                with mock.patch.object(ccs, "CONTENT", root / "content"):
                    unmapped = ccs.main([])
                    with mock.patch.object(ccs, "GUIDE_DOSSIERS", {"g": "gone"}):
                        missing = ccs.main([])
        self.assertEqual((unmapped, missing), (2, 2))
        self.assertIn("guide 'g' has no dossier in GUIDE_DOSSIERS", err.getvalue())
        self.assertIn("ledger not found", err.getvalue())

    def test_empty_front_matter_does_not_read_the_body(self) -> None:
        # The optional block was greedy: "---" then "---" read on to the next "---" in the body.
        text = "---\n---\nsources:\n  - 'https://body.example'\n---\n"
        self.assertEqual(ccs.front_matter_citations(text), ([], []))


if __name__ == "__main__":
    unittest.main()
