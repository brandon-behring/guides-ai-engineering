"""Tests for blind_check.py. Run: python3 -m unittest discover -s scripts/research -v"""

from __future__ import annotations

import contextlib
import doctest
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blind_check as bc  # noqa: E402

OLD = "Widgets were retired in 2025."
NEW = "Widgets are still sold; the 2026 catalogue lists three."
SOURCE = "<html><body><p>The 2026 catalogue lists three widgets.</p><p>Widgets are still sold.</p>"
PAGE = (
    "<html><nav>Menu</nav><main><h1>Widgets</h1><p>" + NEW + "</p>"
    '<span class="katex-mathml">x</span><p>Other text.</p></main></html>'
)


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(bc, optionflags=doctest.ELLIPSIS))
    return tests


class BlindCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.dist, self.demos, self.out = root / "dist", root / "data", root / "out"
        (self.dist / "chapters" / "g" / "s").mkdir(parents=True)
        (self.dist / "chapters" / "g" / "s" / "index.html").write_text(PAGE, encoding="utf-8")
        self.demos.mkdir()
        (self.demos / "d.json").write_text(json.dumps({"items": [{"x": "A demo answer."}]}))
        (root / "cache").mkdir()
        (root / "cache" / "w.html").write_text(SOURCE, encoding="utf-8")
        self.manifest = root / "manifest.yml"
        entry = {"source_url": "https://e.x/w", "fetched_at": "2026-12-07", "text_path": "w.html"}
        manifest = {"cache_root": str(root / "cache"), "entries": [entry]}
        self.manifest.write_text(yaml.safe_dump(manifest), encoding="utf-8")
        self.entry = {
            "id": "B1",
            "correction": "C99",
            "topic": "Are widgets still sold?",
            "old_claim": OLD,
            "sources": ["https://e.x/w"],
            "pages": ["g/s"],
            "demos": ["d.json"],
        }
        self.spec = root / "spec.yml"
        self.spec.write_text(yaml.safe_dump({"entries": [self.entry]}), encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_main(self, command: str) -> tuple[int, str]:
        """Run main() for *command* on the fixture; return (exit code, stdout)."""
        out, err = io.StringIO(), io.StringIO()
        argv = [command, "--out", str(self.out), "--spec", str(self.spec), "--dist", str(self.dist)]
        argv += ["--demos", str(self.demos), "--manifest", str(self.manifest)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = bc.main(argv)
        return code, out.getvalue() + err.getvalue()

    def write_found(self, quote: str, page: str = "g/s") -> None:
        row = {"id": "B1", "page": page, "quote": quote, "other_answers": [], "note": ""}
        (self.out / "find" / "batch-1" / "found.json").write_text(json.dumps([row]))

    def write_verdicts(self, verdicts: dict[str, tuple[str, str]]) -> None:
        """Write the checker's answers; *verdicts* maps kind to (verdict, quote)."""
        key = json.loads((self.out / "keys" / "batch-1.json").read_text())
        rows = [
            {
                "id": tid,
                "verdict": verdicts[k["kind"]][0],
                "source": "S1",
                "quote": verdicts[k["kind"]][1],
                "reason": "",
            }
            for tid, k in key.items()
        ]
        (self.out / "check" / "batch-1" / "verdicts.json").write_text(json.dumps(rows))

    def pack_both(self) -> None:
        self.assertEqual(self.run_main("find-pack")[0], 0)
        self.write_found(NEW)
        self.assertEqual(self.run_main("check-pack")[0], 0)

    def test_finder_packet_holds_topics_and_pages_only(self) -> None:
        code, _ = self.run_main("find-pack")
        folder = self.out / "find" / "batch-1"
        packet = "".join(p.read_text() for p in folder.rglob("*") if p.is_file())
        self.assertEqual(code, 0)
        self.assertIn("Are widgets still sold?", packet)
        self.assertIn(NEW, (folder / "pages" / "g__s.txt").read_text())
        self.assertNotIn("Menu", (folder / "pages" / "g__s.txt").read_text())
        for secret in (OLD, "C99", "https://e.x/w", "catalogue lists three widgets"):
            self.assertNotIn(secret, packet)
        self.assertTrue((folder / "demos" / "d.json").is_file())

    def test_check_pack_refuses_a_passage_not_on_the_page(self) -> None:
        self.run_main("find-pack")
        self.write_found("Widgets were never sold.")
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage is not on g/s", output)
        self.assertFalse((self.out / "check").exists())

    def test_check_pack_accepts_a_passage_from_a_demo_file(self) -> None:
        self.run_main("find-pack")
        self.write_found("A demo answer.", page="d.json")
        self.assertEqual(self.run_main("check-pack")[0], 0)

    def test_checker_packet_does_not_say_which_statement_is_old(self) -> None:
        self.pack_both()
        folder = self.out / "check" / "batch-1"
        statements = (folder / "statements.md").read_text()
        self.assertIn(OLD, statements)
        self.assertIn(NEW, statements)
        for secret in (r"\bold\b", r"\bnew\b", "B1", "C99", "Are widgets still sold"):
            self.assertIsNone(re.search(secret, statements, re.I), secret)
        self.assertFalse(any("key" in p.name for p in folder.rglob("*")))
        key = json.loads((self.out / "keys" / "batch-1.json").read_text())
        self.assertEqual(sorted(k["kind"] for k in key.values()), ["new", "old"])

    def test_shuffle_is_reproducible(self) -> None:
        self.pack_both()
        first = (self.out / "keys" / "batch-1.json").read_text()
        self.run_main("check-pack")
        self.assertEqual((self.out / "keys" / "batch-1.json").read_text(), first)

    def test_verify_passes_when_old_is_rejected_and_new_supported(self) -> None:
        self.pack_both()
        self.write_verdicts(
            {
                "old": ("contradicted", "Widgets are still sold."),
                "new": ("supported", "The 2026 catalogue lists three widgets."),
            }
        )
        code, output = self.run_main("verify")
        self.assertEqual(code, 0, output)
        self.assertIn("1/1 corrections pass", output)

    def test_verify_fails_each_way(self) -> None:
        cases = {
            "old claim was judged 'supported'": {
                "old": ("supported", "Widgets are still sold."),
                "new": ("supported", "Widgets are still sold."),
            },
            "page's passage was judged 'partly supported'": {
                "old": ("not supported", "Widgets are still sold."),
                "new": ("partly supported", "Widgets are still sold."),
            },
            "quoted passage is not on S1.txt": {
                "old": ("contradicted", "Widgets were discontinued."),
                "new": ("supported", "Widgets are still sold."),
            },
            "unknown verdict 'maybe'": {
                "old": ("maybe", "Widgets are still sold."),
                "new": ("supported", "Widgets are still sold."),
            },
        }
        for message, verdicts in cases.items():
            with self.subTest(message):
                self.pack_both()
                self.write_verdicts(verdicts)
                code, output = self.run_main("verify")
                self.assertEqual(code, 1)
                self.assertIn(message, output)

    def test_adjudication_accepts_only_a_partly_supported_passage(self) -> None:
        self.pack_both()
        self.write_verdicts(
            {
                "old": ("not supported", "Widgets are still sold."),
                "new": ("partly supported", "Widgets are still sold."),
            }
        )
        ruling = Path(self.tmp.name) / "adjudication.yml"
        ruling.write_text("entries:\n- {id: B1, accepted_because: the advice is the page's own}\n")
        out = io.StringIO()
        argv = ["verify", "--out", str(self.out), "--spec", str(self.spec)]
        argv += ["--dist", str(self.dist), "--demos", str(self.demos)]
        with contextlib.redirect_stdout(out):
            self.assertEqual(bc.main(argv + ["--adjudication", str(ruling)]), 0)
        self.assertIn("B1 (new) accepted on review: the advice is the page's own", out.getvalue())
        self.write_verdicts(
            {
                "old": ("supported", "Widgets are still sold."),
                "new": ("partly supported", "Widgets are still sold."),
            }
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(bc.main(argv + ["--adjudication", str(ruling)]), 1)

    def test_old_claim_partly_supported_passes_only_with_an_old_adjudication(self) -> None:
        self.pack_both()
        self.write_verdicts(
            {
                "old": ("partly supported", "Widgets are still sold."),
                "new": ("supported", "Widgets are still sold."),
            }
        )
        argv = ["verify", "--out", str(self.out), "--spec", str(self.spec)]
        argv += ["--dist", str(self.dist), "--demos", str(self.demos)]
        new_only = Path(self.tmp.name) / "new_only.yml"
        new_only.write_text("entries:\n- {id: B1, accepted_because: the page's own}\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(bc.main(argv + ["--adjudication", str(new_only)]), 1)
        self.assertIn("the old claim was judged 'partly supported'", out.getvalue())
        old = Path(self.tmp.name) / "old.yml"
        old.write_text(
            "entries:\n- {id: B1, kind: old, accepted_because: the checker named the overreach}\n"
        )
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(bc.main(argv + ["--adjudication", str(old)]), 0)
        self.assertIn("B1 (old) accepted on review: the checker named", out.getvalue())
        self.write_verdicts(
            {
                "old": ("supported", "Widgets are still sold."),
                "new": ("supported", "Widgets are still sold."),
            }
        )
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(bc.main(argv + ["--adjudication", str(old)]), 1)

    def test_adjudication_rejects_an_unknown_kind_and_a_duplicate(self) -> None:
        bad = Path(self.tmp.name) / "bad.yml"
        bad.write_text("entries:\n- {id: B1, kind: maybe, accepted_because: x}\n")
        with self.assertRaisesRegex(ValueError, "kind 'maybe'"):
            bc.load_adjudication(bad)
        bad.write_text(
            "entries:\n- {id: B1, accepted_because: x}\n- {id: B1, kind: new, accepted_because: y}\n"
        )
        with self.assertRaisesRegex(ValueError, "adjudicated twice"):
            bc.load_adjudication(bad)

    def test_verify_skips_keys_of_entries_outside_the_run(self) -> None:
        self.pack_both()
        self.write_verdicts(
            {
                "old": ("supported", "Widgets are still sold."),
                "new": ("supported", "Widgets are still sold."),
            }
        )
        problems = bc.verify([self.entry], self.out, self.dist, self.demos)
        self.assertTrue(any("the old claim was judged 'supported'" in p for p in problems))
        self.assertEqual(bc.verify([], self.out, self.dist, self.demos), [])

    def test_entries_option_limits_the_run_and_rejects_unknown_ids(self) -> None:
        code, output = self.run_main("find-pack")
        self.assertEqual(code, 0)
        out, err = io.StringIO(), io.StringIO()
        argv = ["find-pack", "--out", str(self.out), "--spec", str(self.spec)]
        argv += ["--dist", str(self.dist), "--entries", "B9"]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(bc.main(argv), 2)
        self.assertIn("not in the spec", err.getvalue())

    def test_verify_fails_when_the_page_has_changed_since_packing(self) -> None:
        self.pack_both()
        self.write_verdicts(
            {
                "old": ("contradicted", "Widgets are still sold."),
                "new": ("supported", "Widgets are still sold."),
            }
        )
        page = self.dist / "chapters" / "g" / "s" / "index.html"
        page.write_text(PAGE.replace(NEW, "Widgets were retired."), encoding="utf-8")
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage is not on g/s", output)

    def test_verify_fails_on_a_missing_verdict_or_an_unpacked_entry(self) -> None:
        self.pack_both()
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertEqual(output.count("no verdict"), 2)
        (self.out / "keys" / "batch-1.json").unlink()
        self.assertIn("B1: no statement was packed", self.run_main("verify")[1])

    def test_a_source_shipped_in_a_script_keeps_its_text(self) -> None:
        body = "Widgets are still sold. " * 200
        page = f"<html><body><p>Menu</p><script>var page = `{body}`;</script></body></html>"
        (Path(self.tmp.name) / "cache" / "w.html").write_text(page, encoding="utf-8")
        self.assertIn("Widgets are still sold.", bc.source_text("https://e.x/w", [self.manifest]))
        self.assertNotIn("Widgets", bc.html_text(page, main_only=False))

    def test_unreadable_input_exits_2(self) -> None:
        self.spec.write_text("entries:\n- {id: B1}\n")
        code, output = self.run_main("find-pack")
        self.assertEqual(code, 2)
        self.assertIn("lacks", output)


if __name__ == "__main__":
    unittest.main()
