"""Tests for find_excerpt.py. Run: python3 -m unittest discover -s scripts/research -v"""

from __future__ import annotations

import contextlib
import doctest
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_ledger as bl  # noqa: E402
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

    def manifest_for(self, entries: list[dict], name: str = "m2.yml") -> Path:
        """Write a manifest of *entries* whose cache_root is the test cache; return its path."""
        root = Path(self.tmp.name)
        manifest = {"cache_root": str(root / "cache"), "entries": entries}
        (root / name).write_text(yaml.safe_dump(manifest), encoding="utf-8")
        return root / name

    def test_crlf_page_keeps_its_line_endings(self) -> None:
        # g4.3: read_text turned \r\n into \n, so the printed span was not in the stored bytes.
        raw = b"<p>Rates\r\n  <em>move</em>.</p>\r\n"
        (Path(self.tmp.name) / "cache" / "crlf.txt").write_bytes(raw)
        entry = {
            "source_url": "https://e.x/crlf",
            "fetched_at": "2026-12-07",
            "text_path": "crlf.txt",
        }
        manifest = self.manifest_for([entry])
        code, out, _ = self.run_main("https://e.x/crlf", "Rates move.", "--manifest", str(manifest))
        self.assertEqual(code, 0)
        span = json.loads(out.splitlines()[0].removeprefix("excerpt: "))
        self.assertEqual(span, "Rates\r\n  <em>move</em>.")
        self.assertIn(span.encode("utf-8"), raw)

    def test_newest_capture_is_chosen_by_time_not_spelling(self) -> None:
        # g4.21: as strings, "2026-12-07T08..." sorted after "2026-12-07 09...", so the older won.
        cache = Path(self.tmp.name) / "cache"
        (cache / "old.txt").write_text("Old words.", encoding="utf-8")
        (cache / "new.txt").write_text("New words.", encoding="utf-8")
        url = "https://e.x/t"
        manifest = self.manifest_for(
            [
                {
                    "source_url": url,
                    "fetched_at": "2026-12-07T08:00:00+00:00",
                    "text_path": "old.txt",
                },
                {
                    "source_url": url,
                    "fetched_at": "2026-12-07 09:00:00+00:00",
                    "text_path": "new.txt",
                },
            ]
        )
        self.assertEqual(fe.cached_text(url, [manifest]), "New words.")

    def test_malformed_manifest_is_reported_not_raised(self) -> None:
        # An entry without text_path raised KeyError, with a traceback, from main.
        no_path = self.manifest_for([{"source_url": "https://e.x/a", "fetched_at": "2026-12-07"}])
        code, _, err = self.run_main("https://e.x/a", "x", "--manifest", str(no_path))
        self.assertEqual(code, 2)
        self.assertIn("text_path must be a non-empty string", err)
        broken = Path(self.tmp.name) / "broken.yml"
        broken.write_text("entries: [\n", encoding="utf-8")
        code, _, err = self.run_main("https://e.x/a", "x", "--manifest", str(broken))
        self.assertEqual(code, 2)
        self.assertIn("not valid YAML", err)

    def test_space_inside_a_word_does_not_match(self) -> None:
        # g4.5: "nowhere" matched "now here", a span whose visible words differ from the phrase.
        self.assertEqual(fe.raw_spans("<p>now here</p>", "nowhere"), [])
        self.assertEqual(
            fe.raw_spans("<p><b>no</b>where</p>", "nowhere"), [("no</b>where", 1, 1, "")]
        )

    def test_occurrence_counts_overlapping_matches(self) -> None:
        # g4.6: a left-to-right count of non-overlapping matches said 2 of 2 for the second
        # visible "aa"; the toolkit counts every start (0, 1, 4, 5), so it is 3 of 4.
        self.assertEqual(fe.raw_spans("aaa aaa", "aa"), [("aa", 1, 4, ""), ("aa", 3, 4, "")])

    @unittest.skipUnless(bl.TOOLKIT.is_file(), f"research_toolkit not found at {bl.TOOLKIT}")
    def test_occurrence_anchors_the_same_span_in_the_toolkit(self) -> None:
        spec = importlib.util.spec_from_file_location("build_excerpt_anchor", bl.TOOLKIT)
        toolkit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(toolkit)
        raw = "\u00e9 aaa aaa"  # the second visible "aa" starts at character 6, byte 7
        _, (span, which, _, _) = fe.raw_spans(raw, "aa")
        self.assertEqual(toolkit.find_span(raw.encode("utf-8"), span, which), (7, 9))

    def test_character_references_match_the_character(self) -> None:
        # codex#18 / gemini#11: "A & B" was not found in "A &amp; B".
        page = "<p>A &amp; B said it&#39;s&nbsp;here &#x2014; twice.</p>"
        self.assertEqual(fe.raw_spans(page, "A & B"), [("A &amp; B", 1, 1, "")])
        self.assertEqual(
            fe.raw_spans(page, "it's here \u2014 twice."),
            [("it&#39;s&nbsp;here &#x2014; twice.", 1, 1, "")],
        )

    def test_script_text_is_labelled_and_listed_last(self) -> None:
        # codex#18: a match inside <script> was offered first, as if a reader saw it.
        raw = "<head><script>t = 'Hidden guidance';</script></head><p>Hidden guidance</p>"
        (Path(self.tmp.name) / "cache" / "s.txt").write_text(raw, encoding="utf-8")
        entry = {"source_url": "https://e.x/s", "fetched_at": "2026-12-07", "text_path": "s.txt"}
        manifest = self.manifest_for([entry])
        code, out, _ = self.run_main(
            "https://e.x/s", "Hidden guidance", "--manifest", str(manifest)
        )
        self.assertEqual(code, 0)
        lines = out.splitlines()
        self.assertEqual(lines[1], "  occurrence: 2  (of 2; give it when total > 1)")
        self.assertEqual(lines[3], "  occurrence: 1  (of 2; give it when total > 1)")
        self.assertEqual(lines[4], "  note: inside a <script> element, which a reader does not see")

    def test_markup_is_read_as_html_reads_it(self) -> None:
        # gemini#11: a bare "<" swallowed text up to the next ">", and a ">" inside a quoted
        # attribute ended the tag, leaking the rest of the attribute as visible text.
        self.assertEqual(
            fe.raw_spans("<p>if x < 5 then y > 2</p>", "x < 5 then"), [("x < 5 then", 1, 1, "")]
        )
        self.assertEqual(fe.raw_spans('<i title="a > Leaked">Shown</i>', "Leaked"), [])
        self.assertEqual(fe.raw_spans("<!-- a > Hidden --><p>x</p>", "Hidden"), [])

    def test_limit_below_one_is_refused(self) -> None:
        # gemini#12: --limit 0 still printed one match.
        with self.assertRaises(ValueError):
            fe.raw_spans("x", "x", limit=0)
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as ctx:
            fe.main(["https://e.x/a", "x", "--limit", "0"])
        self.assertEqual(ctx.exception.code, 2)
        self.assertIn("--limit must be at least 1", err.getvalue())

    def test_printed_excerpt_reads_back_unchanged_as_yaml(self) -> None:
        # gemini#18: JSON leaves U+2028 and NEL raw, and YAML folds them into spaces.
        raw = "<p>one\u2028two\x85three</p>"
        (Path(self.tmp.name) / "cache" / "u.txt").write_text(raw, encoding="utf-8")
        entry = {"source_url": "https://e.x/u", "fetched_at": "2026-12-07", "text_path": "u.txt"}
        manifest = self.manifest_for([entry])
        code, out, _ = self.run_main("https://e.x/u", "one", "--manifest", str(manifest))
        self.assertEqual(code, 0)
        first = out.splitlines()[0]
        self.assertEqual(yaml.safe_load(first)["excerpt"], "one")
        quoted = fe.yaml_quoted("one\u2028two\x85three")
        self.assertEqual(yaml.safe_load(f"excerpt: {quoted}")["excerpt"], "one\u2028two\x85three")
        self.assertTrue(quoted.isascii())

    def test_paths_resolve_against_the_manifest_folder(self) -> None:
        # codex#9: a relative cache_root was read from the working directory, and a missing one
        # became ~/Claude/research_cache; the toolkit resolves both against the manifest's folder.
        root = Path(self.tmp.name)
        (root / "cache" / "r.txt").write_text("Relative root.", encoding="utf-8")
        (root / "local.txt").write_text("No root.", encoding="utf-8")
        with_root = root / "with_root.yml"
        with_root.write_text(
            "cache_root: cache\nentries:\n"
            "- {source_url: 'https://e.x/r', fetched_at: 2026-12-07, text_path: r.txt}\n"
        )
        no_root = root / "no_root.yml"
        no_root.write_text(
            "entries:\n"
            "- {source_url: 'https://e.x/n', fetched_at: 2026-12-07, text_path: local.txt}\n"
        )
        here = Path.cwd()
        os.chdir("/")
        try:
            texts = (
                fe.cached_text("https://e.x/r", [with_root]),
                fe.cached_text("https://e.x/n", [no_root]),
            )
        finally:
            os.chdir(here)
        self.assertEqual(texts, ("Relative root.", "No root."))

    def test_a_revisit_leads_to_the_capture_it_refers_to(self) -> None:
        # codex#7: the newest record of a re-fetched page is a revisit with no text_path.
        (Path(self.tmp.name) / "cache" / "body.txt").write_text("Body.", encoding="utf-8")
        manifest = self.manifest_for(
            [
                {
                    "cache_id": "c1",
                    "source_url": "https://e.x/v",
                    "fetched_at": "2026-12-01",
                    "text_path": "body.txt",
                },
                {
                    "cache_id": "r1",
                    "source_url": "https://e.x/v",
                    "fetched_at": "2026-12-07",
                    "record_type": "revisit",
                    "refers_to_cache_id": "c1",
                },
            ]
        )
        self.assertEqual(fe.cached_text("https://e.x/v", [manifest]), "Body.")


if __name__ == "__main__":
    unittest.main()
