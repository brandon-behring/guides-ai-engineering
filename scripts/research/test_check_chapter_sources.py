"""Tests for check_chapter_sources.py. Run: python3 -m unittest discover -s scripts/research -v"""

from __future__ import annotations

import doctest
import sys
import tempfile
import unittest
from pathlib import Path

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


class CheckTests(unittest.TestCase):
    def test_reports_each_unledgered_url_with_its_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content" / "g").mkdir(parents=True)
            (root / "content" / "g" / "01-x.mdx").write_text(CHAPTER, encoding="utf-8")
            ledger = root / "ledger.yml"
            ledger.write_text(
                "entries:\n- {source_url: 'https://in.example/a'}\n", encoding="utf-8"
            )
            problems = ccs.check(["g"], [ledger], root / "content")
        self.assertEqual(len(problems), 2)
        self.assertTrue(
            problems[0].endswith(":5: sources cites https://out.example/b, which is in no ledger")
        )
        self.assertTrue(
            problems[1].endswith(
                ":15: DatedCallout cites https://out.example/d, which is in no ledger"
            )
        )

    def test_the_repository_passes_for_corrected_guides(self) -> None:
        repo = Path(__file__).resolve().parents[2]
        ledger = repo / "docs/research/existing_guides_refresh/evidence_ledger.yml"
        problems = ccs.check(["working-with-ai"], [ledger], repo / "src/content")
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
