"""Tests for known_false.py: the phrase file, the self-test, the scan, the baseline and exit codes.

Run: python3 -m unittest discover -s scripts/freshness -v
"""

from __future__ import annotations

import contextlib
import doctest
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import known_false as kf  # noqa: E402

HEADER = "\t".join(kf.COLUMNS)
BASELINE = Path(__file__).resolve().with_name("known_false_baseline.tsv")


def make_tree(root: Path) -> None:
    """Create every content root under *root*, empty."""
    for rel in kf.CONTENT_ROOTS:
        (root / rel).mkdir(parents=True, exist_ok=True)


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(kf, optionflags=doctest.ELLIPSIS))
    return tests


class PhraseFileTests(unittest.TestCase):
    def test_every_fixture_matches_its_pattern(self) -> None:
        self.assertEqual(kf.self_test(kf.load_phrases()), [])

    def test_ids_are_unique_and_sources_are_links(self) -> None:
        phrases = kf.load_phrases()
        self.assertEqual(len({p.id for p in phrases}), len(phrases))
        self.assertTrue(all(p.source.startswith("https://") for p in phrases))

    def test_every_note_names_its_corrections_entry(self) -> None:
        corrections = (kf.REPO / "CORRECTIONS.md").read_text(encoding="utf-8")
        for phrase in kf.load_phrases():
            entry = phrase.note.split(".")[0]
            self.assertRegex(entry, r"^C\d+$", phrase.id)
            self.assertIn(f"### {entry} ", corrections, phrase.id)
            self.assertIn(f"`{phrase.id}`", corrections, phrase.id)

    def test_wrong_header_is_an_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "header"):
            kf.parse_phrases("id\tpattern\nx\ty\n")

    def test_short_row_is_an_error_naming_its_line(self) -> None:
        with self.assertRaisesRegex(ValueError, r":3: expected 5"):
            kf.parse_phrases(f"# comment\n{HEADER}\nx\tfoo\tsay foo\n")

    def test_bad_regex_is_an_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "bad pattern"):
            kf.parse_phrases(f"{HEADER}\nx\t(unclosed\tsay\thttps://e\tn\n")

    def test_duplicate_id_is_an_error(self) -> None:
        row = "x\tfoo\tsay foo\thttps://e\tn"
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            kf.parse_phrases(f"{HEADER}\n{row}\n{row}\n")

    def test_header_without_rows_is_an_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "no phrases"):
            kf.parse_phrases(f"{HEADER}\n")

    def test_pattern_that_misses_its_fixture_fails_the_self_test(self) -> None:
        phrases = kf.parse_phrases(f"{HEADER}\nx\tfoo\tsay bar\thttps://e\tn\n")
        self.assertEqual(kf.self_test(phrases), ["x"])


class PatternScopeTests(unittest.TestCase):
    """The corrected wording must pass; only the old form may match."""

    def phrase(self, pid: str) -> kf.Phrase:
        return next(p for p in kf.load_phrases() if p.id == pid)

    def test_corrected_benchmark_sentence_passes(self) -> None:
        ok = (
            "OpenAI stopped reporting SWE-bench Verified in February 2026 and urged others to stop."
        )
        self.assertIsNone(self.phrase("swebv-trust-target").pattern.search(ok))
        self.assertIsNone(self.phrase("swebv-retired").pattern.search(ok))

    def test_sampling_semantics_are_not_flagged(self) -> None:
        ok = "Lowering the temperature sharpens the distribution toward the most likely token."
        self.assertIsNone(self.phrase("temperature-as-fix").pattern.search(ok))

    def test_mcp_deprecation_wording_passes(self) -> None:
        ok = "MCP 2026-07-28 deprecated roots, sampling and logging; they still work."
        self.assertIsNone(self.phrase("mcp-features-removed").pattern.search(ok))
        self.assertIsNone(self.phrase("cimd-replaces-dcr").pattern.search(ok))

    def test_us_scoped_greenhouse_figure_passes(self) -> None:
        ok = "nearly two-thirds of US job seekers (63%) have faced an AI interview"
        self.assertIsNone(self.phrase("greenhouse-63-all").pattern.search(ok))


class ScanTests(unittest.TestCase):
    def test_every_fixture_planted_in_a_chapter_is_reported(self) -> None:
        phrases = kf.load_phrases()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            page = root / "src/content/evaluation/planted.mdx"
            page.parent.mkdir(parents=True)
            page.write_text("intro\n" + "\n".join(p.fixture for p in phrases) + "\n", "utf-8")
            hit_ids = {pid for _, _, pid in kf.scan(root, phrases)}
        self.assertEqual(hit_ids, {p.id for p in phrases})

    def test_hit_names_path_and_line(self) -> None:
        phrase = kf.load_phrases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            (root / "companion/notes.md").write_text(f"a\nb\n{phrase.fixture}\n", "utf-8")
            self.assertEqual(kf.scan(root, [phrase]), [("companion/notes.md", 3, phrase.id)])

    def test_quiz_distractors_are_skipped_but_explanations_are_scanned(self) -> None:
        phrase = kf.load_phrases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            quiz = root / "src/data/q_demo.json"
            quiz.write_text(
                "{\n"
                '  "items": [{\n'
                '    "candidates": [\n'
                f'      "{phrase.fixture}",\n'
                '      "the right answer"\n'
                "    ],\n"
                '    "correct": "the right answer",\n'
                f'    "explanation": "{phrase.fixture}"\n'
                "  }]\n"
                "}\n",
                "utf-8",
            )
            self.assertEqual(kf.scan(root, [phrase]), [("src/data/q_demo.json", 8, phrase.id)])

    def test_other_suffixes_and_node_modules_are_skipped(self) -> None:
        phrase = kf.load_phrases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            (root / "companion/budget.py").write_text(phrase.fixture, "utf-8")
            vendored = root / "src/content/node_modules/pkg"
            vendored.mkdir(parents=True)
            (vendored / "README.md").write_text(phrase.fixture, "utf-8")
            self.assertEqual(kf.scan(root, [phrase]), [])

    def test_missing_content_root_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "content root"):
                kf.scan(Path(tmp), kf.load_phrases())

    def test_repository_has_no_hit_outside_the_baseline(self) -> None:
        phrases = kf.load_phrases()
        allowed = (
            kf.load_baseline(BASELINE, {p.id for p in phrases}) if BASELINE.exists() else set()
        )
        new = [h for h in kf.scan(kf.REPO, phrases) if (h[0], h[2]) not in allowed]
        self.assertEqual(new, [])


class MainTests(unittest.TestCase):
    def run_main(self, *argv: str) -> tuple[int, str, str]:
        """Run main() with *argv*; return (exit code, stdout, stderr)."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = kf.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_self_test_exits_0(self) -> None:
        code, out, _ = self.run_main("--self-test")
        self.assertEqual(code, 0)
        self.assertIn("fixtures match", out)

    def test_planted_phrase_exits_1_and_is_named(self) -> None:
        phrase = kf.load_phrases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            (root / "src/content/x.mdx").write_text(phrase.fixture + "\n", "utf-8")
            code, out, _ = self.run_main("--root", tmp)
        self.assertEqual(code, 1)
        self.assertIn(f"src/content/x.mdx:1: {phrase.id} [NEW]", out)

    def test_baselined_hit_exits_0(self) -> None:
        phrase = kf.load_phrases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            (root / "src/content/x.mdx").write_text(phrase.fixture + "\n", "utf-8")
            base = root / "b.tsv"
            base.write_text(f"src/content/x.mdx\t{phrase.id}\n", "utf-8")
            code, out, _ = self.run_main("--root", tmp, "--baseline", str(base))
        self.assertEqual(code, 0)
        self.assertIn("[baselined]", out)

    def test_stale_baseline_row_exits_1(self) -> None:
        phrase = kf.load_phrases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            base = root / "b.tsv"
            base.write_text(f"src/content/gone.mdx\t{phrase.id}\n", "utf-8")
            code, out, _ = self.run_main("--root", tmp, "--baseline", str(base))
        self.assertEqual(code, 1)
        self.assertIn("stale baseline row", out)

    def test_baseline_with_unknown_id_exits_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_tree(root)
            base = root / "b.tsv"
            base.write_text("src/content/x.mdx\tno-such-id\n", "utf-8")
            code, _, err = self.run_main("--root", tmp, "--baseline", str(base))
        self.assertEqual(code, 2)
        self.assertIn("unknown id", err)

    def test_missing_root_exits_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            code, _, err = self.run_main("--root", tmp)
        self.assertEqual(code, 2)
        self.assertIn("content root", err)


if __name__ == "__main__":
    unittest.main()
