"""Tests for find_excerpt.py. Run: python3 -m unittest discover -s scripts/research -v"""

from __future__ import annotations

import contextlib
import doctest
import io
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import find_excerpt as fe  # noqa: E402


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(fe, optionflags=doctest.ELLIPSIS))
    return tests


class FindExcerptTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "cache").mkdir()
        page = '<meta content="Rates move.">\n<p>Rates\n  <em>move</em>.</p>'
        (root / "cache" / "a.txt").write_text(page, encoding="utf-8")
        manifest = {
            "cache_root": str(root / "cache"),
            "entries": [
                {
                    "cache_id": "c_old",
                    "source_url": "https://e.x/a",
                    "fetched_at": "2026-01-01",
                    "text_path": "missing.txt",
                },
                {
                    "cache_id": "c_new",
                    "source_url": "https://e.x/a",
                    "fetched_at": "2026-12-07",
                    "text_path": "a.txt",
                },
            ],
        }
        self.manifest = root / "m.yml"
        self.manifest.write_text(yaml.safe_dump(manifest), encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_main(self, *args: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = fe.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_newest_capture_and_markup_and_newlines(self) -> None:
        code, out, _ = self.run_main(
            "https://e.x/a", "Rates move.", "--manifest", str(self.manifest)
        )
        self.assertEqual(code, 0)
        # The meta attribute is inside a tag, so only the body sentence is a visible match.
        self.assertIn('excerpt: "Rates\\n  <em>move</em>."', out)
        self.assertIn("occurrence: 1  (of 1", out)

    def test_not_found_and_unknown_url(self) -> None:
        self.assertEqual(
            self.run_main("https://e.x/a", "absent", "--manifest", str(self.manifest))[0], 1
        )
        code, _, err = self.run_main("https://e.x/b", "x", "--manifest", str(self.manifest))
        self.assertEqual(code, 2)
        self.assertIn("is in none of", err)

    def test_empty_phrase_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            fe.raw_spans("abc", "   ")


if __name__ == "__main__":
    unittest.main()
