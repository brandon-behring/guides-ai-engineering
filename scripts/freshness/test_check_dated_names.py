"""Tests for scripts/check_dated_names.py: the name list, scope rules, baseline ratchet, exit codes.

Run: python3 -m unittest discover -s scripts/freshness -v
"""

from __future__ import annotations

import contextlib
import doctest
import io
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_dated_names as cdn  # noqa: E402



def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(cdn, optionflags=doctest.ELLIPSIS))
    return tests


def make_repo(chapter: str = "", demo: str | None = None) -> tempfile.TemporaryDirectory:
    """Create a throwaway repo with one chapter (and optionally one demo); return its tempdir."""
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    (root / "src/content/guide").mkdir(parents=True)
    (root / "src/data").mkdir(parents=True)
    (root / "src/content/guide/01-x.mdx").write_text(chapter, "utf-8")
    if demo is not None:
        (root / "src/data/x_demo.json").write_text(demo, "utf-8")
    return tmp


def hit_ids(text: str) -> list[str]:
    """Return the ids the lint reports for *text* placed in a chapter body."""
    with make_repo(text) as tmp:
        return [nid for _, _, nid, _ in cdn.scan(Path(tmp), cdn.load_names())]


class NameListTests(unittest.TestCase):
    def test_list_parses_with_unique_ids_and_known_kinds(self) -> None:
        names = cdn.load_names()
        self.assertEqual(len({n.id for n in names}), len(names))
        self.assertTrue(all(n.kind in cdn.KINDS for n in names))

    def test_bad_kind_and_bad_regex_and_duplicates_are_errors(self) -> None:
        head = "\t".join(cdn.COLUMNS)
        with self.assertRaisesRegex(ValueError, "kind must be"):
            cdn.parse_names(f"{head}\nx\tX\tperson\t\n")
        self.assertEqual(cdn.parse_names(f"{head}\nx\tX\tlaw\t\n")[0].kind, "law")
        with self.assertRaisesRegex(ValueError, "bad pattern"):
            cdn.parse_names(f"{head}\nx\t(X\tcompany\t\n")
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            cdn.parse_names(f"{head}\nx\tX\tcompany\t\nx\tY\tcompany\t\n")
        with self.assertRaisesRegex(ValueError, "header"):
            cdn.parse_names("id\tpattern\nx\tX\n")


class PatternTests(unittest.TestCase):
    """Each listed name is caught; the ordinary word it resembles is not."""

    def test_names_are_caught(self) -> None:
        caught = {
            "OpenAI ships": "openai",
            "Google's round": "google",
            "Meta runs a round": "meta",
            "use Claude Code": "claude",
            "GPT-4o is": "gpt",
            "o3-mini is": "o-series",
            "Perplexity's guide says": "perplexity-co",
            "Perplexity is the exponentiated loss.": "perplexity-co",  # names-ok when durable
            "Perplexity runs a recorded round": "perplexity-co",
            "with Copilot, Cursor, or": "coding-products",
            "a CoderPad round": "hiring-platforms",
            "Indeed's data shows": "hiring-platforms",
            "TechCrunch reported": "press-secondary",
            "Elicit says it asks": "hiring-employers",
            "Assembled says": "hiring-employers",
            "a Chakra session": "hiring-products",
            "on Zoom so it is recorded": "hiring-products",
            "New York City's Local Law 144": "hiring-law",
            "the EU AI Act lists": "hiring-law",
            "the FAANG companies": "hiring-employers",
            "in VS Code": "hiring-products",
            "an AEDT under the rule": "hiring-law",
            "Tolans.com says": "hiring-employers",
            # Wave 2 review (g13-07, g13-11, g13-16, g13-31, g13-33): each of these was missed.
            "Perplexity is explicit that candidates may use AI.": "perplexity-co",
            "Perplexity was the first to publish its round.": "perplexity-co",
            "Perplexity on its candidate page says so.": "perplexity-co",
            "TeamBlind threads say so.": "hiring-platforms",
            "Micro1 runs the interview.": "hiring-platforms",
            "Interviewing.io reports a survey.": "hiring-platforms",
            "Indeed\u2019s data shows it.": "hiring-platforms",
            "Blind\u2019s survey says so.": "hiring-platforms",
            "First Round\u2019s article says so.": "press-secondary",
            "Assembled\u2019s post says so.": "hiring-employers",
            "Under \u00a7\u00a03-717 of the code.": "hiring-law",
            "Annex III lists employment as high-risk.": "hiring-law",
            "Article 26 requires a deployer to inform.": "hiring-law",
            "Illinois HB 3773 amends the Act.": "hiring-law",
            "Colorado SB 24-205 was delayed.": "hiring-law",
            "Colorado's SB24-205 was delayed.": "hiring-law",
            "The EEOC withdrew its guidance.": "hiring-law",
        }
        for text, nid in caught.items():
            self.assertIn(nid, hit_ids(text), text)

    def test_ordinary_words_are_not_caught(self) -> None:
        for text in (
            "Meta-evaluation checks the judge.",
            "Perplexity measures how surprised the model is.",
            "Perplexity of 12 on held-out text.",
            "Cursor position and Cursor-based pagination.",
            "the arguments cohere into one design",
            "GPT-3 showed in-context learning.",
            "a meta-analysis, an apple, a sonnet",
            "O(1) lookups",
            "Indeed, the round changed.",
            "Assembled context goes first.",
            "Zoom in on the failing stage.",
            "Blind check of the corrections.",
            "a first round review of the code",
            # Wave 2 review (g13-10, g13-16, g13-31): each of these was a false hit.
            "Perplexity falls as training proceeds.",
            "a Fortune 500 enterprise",
            "the Dice coefficient of the masks",
            "Zoom into the failing trace.",
            "a PyTorch training loop",
        ):
            self.assertEqual(hit_ids(text), [], text)


class ScopeTests(unittest.TestCase):
    def test_inside_dated_callout_is_allowed_including_the_tag(self) -> None:
        text = (
            "Intro.\n"
            '<DatedCallout asOf="2026-11-02" source="OpenAI" href="https://openai.com/x">\n'
            "OpenAI stopped reporting it.\n"
            "</DatedCallout>\n"
            "After: Anthropic.\n"
        )
        with make_repo(text) as tmp:
            hits = cdn.scan(Path(tmp), cdn.load_names())
        self.assertEqual([(line, nid) for _, line, nid, _ in hits], [(5, "anthropic")])

    def test_one_line_callout_closes(self) -> None:
        text = '<DatedCallout asOf="2026-11-02" source="x" href="https://x">Google</DatedCallout>\nGoogle\n'
        self.assertEqual(hit_ids(text), ["google"])

    def test_sources_and_provenance_skipped_but_title_and_los_scanned(self) -> None:
        text = (
            "---\n"
            'title: "What Google tests"\n'
            "sources:\n"
            '  - { tier: T1, url: "https://openai.com/a", label: "OpenAI — post" }\n'
            "provenance:\n"
            '  ai_tools: ["Claude (Anthropic)"]\n'
            "los:\n"
            '  - { id: X-1.1, statement: "Explain Meta\'s round" }\n'
            "---\n"
            "Body.\n"
        )
        self.assertEqual(sorted(hit_ids(text)), ["google", "meta"])

    def test_urls_imports_and_names_ok_lines_are_skipped(self) -> None:
        text = (
            "import DatedCallout from '../../components/DatedCallout.astro';\n"
            "See [the post](https://openai.com/index/x) for details.\n"
            "DeepSeek-V2 introduced MLA {/* names-ok: paper title */}\n"
            "DeepSeek-V2 introduced MLA {/* names-ok: */}\n"
        )
        with make_repo(text) as tmp:
            hits = cdn.scan(Path(tmp), cdn.load_names())
        self.assertEqual([(line, nid) for _, line, nid, _ in hits], [(4, "deepseek")])

    def test_demo_json_is_scanned_and_frontmatter_pages_are_not(self) -> None:
        with make_repo("", demo='{"explanation": "Meta and Canva shipped it"}\n') as tmp:
            root = Path(tmp)
            (root / "src/content/frontmatter").mkdir()
            (root / "src/content/frontmatter/authors.mdx").write_text("Anthropic", "utf-8")
            ids = sorted(nid for _, _, nid, _ in cdn.scan(root, cdn.load_names()))
        self.assertEqual(ids, ["canva", "meta"])

    def test_missing_folder_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "missing"):
                cdn.scan(Path(tmp), cdn.load_names())


class BaselineTests(unittest.TestCase):
    def test_repository_has_no_hit(self) -> None:
        self.assertEqual(cdn.scan(cdn.REPO, cdn.load_names()), [])

    def test_malformed_and_unknown_rows_are_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "b.tsv"
            for body, msg in (
                ("a.mdx\topenai\n", "expected"),
                ("a.mdx\topenai\t0\n", "count >= 1"),
                ("a.mdx\tnobody\t1\n", "unknown id"),
                ("a.mdx\topenai\t1\na.mdx\topenai\t2\n", "duplicate row"),
            ):
                f.write_text(body, "utf-8")
                with self.assertRaisesRegex(ValueError, msg):
                    cdn.load_baseline(f, {"openai"})

    def test_shrink_never_raises_or_adds(self) -> None:
        hits = [("a.mdx", 1, "openai", "OpenAI")] * 3 + [("b.mdx", 1, "meta", "Meta")]
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "b.tsv"
            f.write_text("# keep me\n", "utf-8")
            changed = cdn.write_shrunk_baseline(
                f, Counter({("a.mdx", "openai"): 1, ("c.mdx", "meta"): 2}), hits
            )
            self.assertEqual(changed, 1)
            self.assertEqual(f.read_text("utf-8").splitlines(), ["# keep me", "a.mdx\topenai\t1"])


class MainTests(unittest.TestCase):
    def run_main(self, *argv: str) -> tuple[int, str, str]:
        """Run main() with *argv*; return (exit code, stdout, stderr)."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cdn.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_new_hit_exits_1_naming_file_and_line(self) -> None:
        with make_repo("ok\nOpenAI says\n") as tmp:
            code, out, _ = self.run_main("--root", tmp)
        self.assertEqual(code, 1)
        self.assertIn("src/content/guide/01-x.mdx:2: openai: 'OpenAI'", out)

    def test_baselined_hit_exits_0_and_stale_row_exits_1(self) -> None:
        with make_repo("OpenAI says\n") as tmp:
            base = Path(tmp) / "b.tsv"
            base.write_text("src/content/guide/01-x.mdx\topenai\t1\n", "utf-8")
            self.assertEqual(self.run_main("--root", tmp, "--baseline", str(base))[0], 0)
            base.write_text("src/content/guide/01-x.mdx\topenai\t2\n", "utf-8")
            code, out, _ = self.run_main("--root", tmp, "--baseline", str(base))
            self.assertEqual(code, 1)
            self.assertIn("stale baseline row", out)
            code, _, _ = self.run_main("--root", tmp, "--baseline", str(base), "--shrink-baseline")
            self.assertEqual(code, 0)

    def test_missing_folder_exits_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            code, _, err = self.run_main("--root", tmp)
        self.assertEqual(code, 2)
        self.assertIn("missing", err)


if __name__ == "__main__":
    unittest.main()
