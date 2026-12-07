"""Tests for blind_check.py. Run: python3 -m unittest discover -s scripts/research -v"""

from __future__ import annotations

import contextlib
import doctest
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blind_check as bc  # noqa: E402

NOUNS = ("widgets", "gadgets", "sprockets", "gizmos", "pulleys", "flanges")
SECOND = "Every page of this chapter was checked again in 2026."
DEMO = "A demo answer that names three widgets."


def texts(i: int) -> dict[str, str]:
    """Return the fixture texts of entry B<i + 1>; B1 is about widgets.

    Examples
    --------
    >>> texts(1)["old"]
    'Gadgets were retired in 2025.'
    """
    noun = NOUNS[i]
    cap = noun.capitalize()
    return {
        "id": f"B{i + 1}",
        "correction": f"C{99 - i}",
        "topic": f"Are {noun} still sold?",
        "page": "g/s" if i == 0 else f"g/p{i + 1}",
        "url": "https://e.x/w" if i == 0 else f"https://e.x/s{i + 1}",
        "old": f"{cap} were retired in 2025.",
        "new": f"{cap} are still sold; the 2026 catalogue lists three.",
        "sold": f"{cap} are still sold in every region.",
        "lists": f"The 2026 catalogue lists three {noun}.",
    }


OLD, NEW, SOLD, LISTS = (texts(0)[k] for k in ("old", "new", "sold", "lists"))


def page_html(t: dict[str, str]) -> str:
    """Return a built chapter page that carries the entry's new passage and SECOND.

    Examples
    --------
    >>> "Menu" in page_html(texts(0))
    True
    """
    return (
        f"<html><nav>Menu</nav><main><h1>{t['id']}</h1><p>{t['new']}</p>"
        f'<span class="katex-mathml">x</span><p>{SECOND}</p><p>Other text.</p></main></html>'
    )


def source_html(t: dict[str, str]) -> str:
    """Return a cached source page that supports the entry's new passage.

    Examples
    --------
    >>> "catalogue" in source_html(texts(0))
    True
    """
    return f"<html><body><p>{t['lists']}</p><p>{t['sold']}</p></body></html>"


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(bc, optionflags=doctest.ELLIPSIS))
    return tests


class Fixture(unittest.TestCase):
    """A spec of N entries B1..BN, each with its own built page and cached source."""

    N = 1

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.dist, self.demos, self.out = self.root / "dist", self.root / "data", self.root / "out"
        self.manifest, self.spec = self.root / "manifest.yml", self.root / "spec.yml"
        self.build(self.N)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def build(self, n: int) -> None:
        """Write the pages, cached sources, manifest, demo and spec of *n* entries."""
        self.items = [texts(i) for i in range(n)]
        cache = self.root / "cache"
        cache.mkdir(exist_ok=True)
        rows = []
        for t in self.items:
            folder = self.dist / "chapters" / t["page"]
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "index.html").write_text(page_html(t), encoding="utf-8")
            (cache / f"{t['id']}.html").write_text(source_html(t), encoding="utf-8")
            rows.append(
                {"source_url": t["url"], "fetched_at": "2026-12-07", "text_path": f"{t['id']}.html"}
            )
        manifest = {"cache_root": str(cache), "entries": rows}
        self.manifest.write_text(yaml.safe_dump(manifest), encoding="utf-8")
        self.demos.mkdir(exist_ok=True)
        (self.demos / "d.json").write_text(json.dumps({"items": [{"x": DEMO}]}))
        self.entries = [
            {
                "id": t["id"],
                "correction": t["correction"],
                "topic": t["topic"],
                "old_claim": t["old"],
                "sources": [t["url"]],
                "pages": [t["page"]],
                **({"demos": ["d.json"]} if t["id"] == "B1" else {}),
            }
            for t in self.items
        ]
        self.entry = self.entries[0]
        self.write_spec()

    def write_spec(self) -> None:
        self.spec.write_text(yaml.safe_dump({"entries": self.entries}), encoding="utf-8")

    def run_main(self, command: str, *extra: str) -> tuple[int, str]:
        """Run main() for *command* on the fixture; return (exit code, stdout and stderr)."""
        out, err = io.StringIO(), io.StringIO()
        argv = [command, "--out", str(self.out), "--spec", str(self.spec), "--dist", str(self.dist)]
        argv += ["--demos", str(self.demos), "--manifest", str(self.manifest), *extra]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = bc.main(argv)
        return code, out.getvalue() + err.getvalue()

    def write_found(
        self, overrides: dict[str, dict] | None = None, ids: list[str] | None = None
    ) -> None:
        """Write found.json in find/batch-1: each entry's new passage, changed by *overrides*."""
        rows = []
        for t in self.items:
            if ids is None or t["id"] in ids:
                row = {"id": t["id"], "page": t["page"], "quote": t["new"], "other_answers": []}
                rows.append({**row, "note": "", **(overrides or {}).get(t["id"], {})})
        (self.out / "find" / "batch-1" / "found.json").write_text(json.dumps(rows))

    def key(self, batch: int = 1) -> dict[str, dict]:
        return json.loads((self.out / "keys" / f"batch-{batch}.json").read_text())

    def statements(self, batch: int = 1) -> dict[str, tuple[str, list[str]]]:
        path = self.out / "check" / f"batch-{batch}" / "statements.md"
        return bc.parse_statements(path.read_text())

    def write_verdicts(
        self,
        verdicts: dict[str, tuple[str, str]] | None = None,
        overrides: dict[tuple[str, str], dict] | None = None,
        batch: int = 1,
    ) -> None:
        """Write the checker's answers in check/batch-<batch>.

        Every statement gets a passing verdict (old contradicted, new supported) quoting its own
        source, with a reason; *verdicts* maps B1's kinds to (verdict, quote), and *overrides*
        maps (entry, kind) to fields that replace the row's.
        """
        packed, by_id = self.statements(batch), {t["id"]: t for t in self.items}
        rows = []
        for tid, k in self.key(batch).items():
            t = by_id[k["entry"]]
            chosen = {"old": ("contradicted", t["sold"]), "new": ("supported", t["lists"])}
            chosen.update(verdicts if verdicts and k["entry"] == "B1" else {})
            verdict, quote = chosen[k["kind"]]
            row = {"id": tid, "verdict": verdict, "source": packed[tid][1][0], "quote": quote}
            change = (overrides or {}).get((k["entry"], k["kind"]), {})
            rows.append({**row, "reason": "the checker's reason", **change})
        (self.out / "check" / f"batch-{batch}" / "verdicts.json").write_text(json.dumps(rows))

    def pack(self, *extra: str) -> None:
        """Run find-pack, write every entry's found passage, and run check-pack."""
        self.assertEqual(self.run_main("find-pack", *extra)[0], 0)
        self.write_found()
        code, output = self.run_main("check-pack", *extra)
        self.assertEqual(code, 0, output)

    @staticmethod
    def ruling(kind: str, reason: str, text: str, eid: str = "B1") -> str:
        """Return an adjudication row, as a YAML flow mapping, bound to the statement *text*."""
        digest = bc.statement_hash(text)
        return (
            f"{{id: {eid}, kind: {kind}, accepted_because: {reason}, statement_sha256: '{digest}'}}"
        )

    def adjudication(self, rows: str) -> Path:
        """Write an adjudication file whose entries are the YAML flow mappings in *rows*."""
        path = self.root / "adjudication.yml"
        path.write_text("entries:\n" + "".join(f"- {row}\n" for row in rows.split(";")))
        return path


class BlindCheckTests(Fixture):
    def test_finder_packet_holds_topics_and_pages_only(self) -> None:
        code, _ = self.run_main("find-pack")
        folder = self.out / "find" / "batch-1"
        packet = "".join(p.read_text() for p in folder.rglob("*") if p.is_file())
        self.assertEqual(code, 0)
        self.assertIn("Are widgets still sold?", packet)
        self.assertIn(NEW, (folder / "pages" / "g__s.txt").read_text())
        self.assertNotIn("Menu", (folder / "pages" / "g__s.txt").read_text())
        for secret in (OLD, "C99", "https://e.x/w", LISTS):
            self.assertNotIn(secret, packet)
        self.assertTrue((folder / "demos" / "d.json").is_file())
        self.assertIn("`demos/d.json` (demo id `d.json`)", packet)

    def test_check_pack_refuses_a_passage_not_on_the_page(self) -> None:
        self.run_main("find-pack")
        self.write_found({"B1": {"quote": "Widgets were never sold to anyone, anywhere."}})
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage is not on g/s", output)
        self.assertFalse((self.out / "check").exists())

    def test_a_finder_passage_needs_six_words(self) -> None:
        self.run_main("find-pack")
        self.write_found({"B1": {"quote": "Widgets are still sold;"}})
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage has 4 word(s); at least 6 are needed", output)

    def test_check_pack_accepts_a_passage_from_a_demo_file(self) -> None:
        self.run_main("find-pack")
        self.write_found({"B1": {"quote": DEMO, "page": "d.json"}})
        self.assertEqual(self.run_main("check-pack")[0], 0)

    def test_unify_folds_dashes_ellipses_and_invisible_characters(self) -> None:
        page = self.dist / "chapters" / "g" / "s" / "index.html"
        styled = "Widgets are still sold – the 2026 cata­logue lists three…"
        page.write_text(f"<main><p>{styled}</p></main>", encoding="utf-8")
        typed = "Widgets are still sold - the 2026 catalogue lists three..."
        self.assertIsNone(bc.passage_problem(self.entry, typed, "g/s", self.dist, self.demos))

    def test_shuffle_is_reproducible(self) -> None:
        self.pack()
        first = (self.out / "keys" / "batch-1.json").read_text()
        self.run_main("check-pack")
        self.assertEqual((self.out / "keys" / "batch-1.json").read_text(), first)

    def test_shuffle_seed_depends_on_the_batch_and_its_statements(self) -> None:
        self.assertEqual(bc.batch_seed(1, [OLD, NEW]), bc.batch_seed(1, [OLD, NEW]))
        self.assertNotEqual(bc.batch_seed(1, [OLD, NEW]), bc.batch_seed(2, [OLD, NEW]))
        self.assertNotEqual(bc.batch_seed(1, [OLD, NEW]), bc.batch_seed(1, [OLD, SECOND]))
        self.assertTrue(bc.batch_seed(1, [OLD]).startswith(f"{bc.SEED}-1-"))

    def test_verify_passes_when_old_is_rejected_and_new_supported(self) -> None:
        self.pack()
        self.write_verdicts({"old": ("contradicted", SOLD), "new": ("supported", LISTS)})
        code, output = self.run_main("verify")
        self.assertEqual(code, 0, output)
        self.assertIn("1/1 corrections pass", output)

    def test_verify_fails_each_way(self) -> None:
        cases = {
            "old claim was judged 'supported'": {
                "old": ("supported", SOLD),
                "new": ("supported", SOLD),
            },
            "page's passage was judged 'partly supported'": {
                "old": ("not supported", SOLD),
                "new": ("partly supported", SOLD),
            },
            "quoted passage is not on S1.txt": {
                "old": ("contradicted", "Widgets were discontinued in every region."),
                "new": ("supported", SOLD),
            },
            "quoted passage has 4 word(s); at least 6 are needed": {
                "old": ("contradicted", "Widgets are still sold."),
                "new": ("supported", SOLD),
            },
            "unknown verdict 'maybe'": {
                "old": ("maybe", SOLD),
                "new": ("supported", SOLD),
            },
        }
        for message, verdicts in cases.items():
            with self.subTest(message):
                self.pack("--force")
                self.write_verdicts(verdicts)
                code, output = self.run_main("verify")
                self.assertEqual(code, 1)
                self.assertIn(message, output)

    def test_adjudication_accepts_only_a_partly_supported_passage(self) -> None:
        self.pack()
        ruling = self.adjudication(self.ruling("new", "the advice is the page's own", NEW))
        self.write_verdicts({"old": ("not supported", SOLD), "new": ("partly supported", SOLD)})
        code, output = self.run_main("verify", "--adjudication", str(ruling))
        self.assertEqual(code, 0, output)
        self.assertIn("B1 (new) accepted on review: the advice is the page's own", output)
        for verdict in ("not supported", "contradicted"):
            with self.subTest(new=verdict):
                self.write_verdicts({"old": ("not supported", SOLD), "new": (verdict, SOLD)})
                code, output = self.run_main("verify", "--adjudication", str(ruling))
                self.assertEqual(code, 1)
                self.assertIn(f"the page's passage was judged {verdict!r}", output)
                self.assertNotIn(") accepted on review", output)
        self.write_verdicts({"old": ("supported", SOLD), "new": ("partly supported", SOLD)})
        self.assertEqual(self.run_main("verify", "--adjudication", str(ruling))[0], 1)

    def test_old_claim_partly_supported_passes_only_with_an_old_adjudication(self) -> None:
        self.pack()
        self.write_verdicts({"old": ("partly supported", SOLD), "new": ("supported", SOLD)})
        new_only = self.adjudication(self.ruling("new", "the page's own", NEW))
        code, output = self.run_main("verify", "--adjudication", str(new_only))
        self.assertEqual(code, 1)
        self.assertIn("the old claim was judged 'partly supported'", output)
        both = self.adjudication(
            self.ruling("old", "the checker named the overreach", OLD)
            + ";"
            + self.ruling("new", "the page's own", NEW)
        )
        code, output = self.run_main("verify", "--adjudication", str(both))
        self.assertEqual(code, 0, output)
        self.assertIn("B1 (old) accepted on review: the checker named", output)
        self.write_verdicts({"old": ("supported", SOLD), "new": ("supported", SOLD)})
        code, output = self.run_main("verify", "--adjudication", str(both))
        self.assertEqual(code, 1)
        self.assertIn("the old claim was judged 'supported'", output)

    def test_adjudication_rejects_an_unknown_kind_and_a_duplicate(self) -> None:
        bad = self.root / "bad.yml"
        bad.write_text("entries:\n- {id: B1, kind: maybe, accepted_because: x}\n")
        with self.assertRaisesRegex(ValueError, "kind 'maybe'"):
            bc.load_adjudication(bad)
        bad.write_text(
            "entries:\n- {id: B1, accepted_because: x}\n"
            "- {id: B1, kind: new, accepted_because: y}\n"
        )
        with self.assertRaisesRegex(ValueError, "adjudicated twice"):
            bc.load_adjudication(bad)
        bad.write_text("entries:\n- {id: B1, kind: other, accepted_because: z}\n")
        self.assertEqual(bc.load_adjudication(bad), {("B1", "other"): bc.Ruling("z", None)})
        bad.write_text("entries:\n- {id: B1, accepted_because: z, statement_sha256: abc}\n")
        with self.assertRaisesRegex(ValueError, "statement_sha256 'abc'; not a sha256"):
            bc.load_adjudication(bad)

    def test_report_lists_only_the_adjudications_it_used(self) -> None:
        self.pack()
        both = self.adjudication(
            self.ruling("new", "own reasoning", NEW)
            + ";"
            + self.ruling("old", "named the overreach", OLD)
        )
        self.write_verdicts({"old": ("contradicted", SOLD), "new": ("supported", LISTS)})
        code, output = self.run_main("verify", "--adjudication", str(both))
        self.assertEqual(code, 0, output)
        self.assertNotIn(") accepted on review", output)
        self.assertIn("B1 (new) adjudication not used: own reasoning", output)
        self.assertIn("B1 (old) adjudication not used: named the overreach", output)
        self.assertIn("(0 of them with a statement accepted on review)", output)
        self.write_verdicts({"old": ("contradicted", SOLD), "new": ("partly supported", LISTS)})
        code, output = self.run_main("verify", "--adjudication", str(both))
        self.assertEqual(code, 0, output)
        self.assertIn("B1 (new) accepted on review: own reasoning", output)
        self.assertIn("B1 (old) adjudication not used", output)
        self.assertIn("1/1 corrections pass (1 of them", output)

    def test_report_counts_failed_ids_from_the_pairs_not_the_messages(self) -> None:
        outcome = bc.Outcome([("B 1:x", "a message that starts with another word")], set())
        self.assertIn("0/1 corrections pass", bc.report([{"id": "B 1:x"}], outcome, {}))

    def test_other_answers_need_review_and_must_be_on_the_page(self) -> None:
        self.run_main("find-pack")
        self.write_found({"B1": {"other_answers": [SECOND]}})
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 0, output)
        self.assertIn(f"B1 other answer on g/s: {SECOND}", output)
        self.write_verdicts()
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn(
            f"B1: an other answer on g/s is not reviewed (adjudicate kind other): {SECOND}", output
        )
        ruling = self.adjudication(self.ruling("other", "it is a second topic", SECOND))
        code, output = self.run_main("verify", "--adjudication", str(ruling))
        self.assertEqual(code, 0, output)
        self.assertIn("B1 (other) accepted on review: it is a second topic", output)
        off_page = "Widgets were retired by every maker in 2025."
        self.write_found({"B1": {"other_answers": [off_page]}})
        code, output = self.run_main("verify", "--adjudication", str(ruling))
        self.assertEqual(code, 1)
        self.assertIn(f"B1: an other answer is not on g/s: {off_page}", output)
        self.assertIn(f"the statement hashes to {bc.statement_hash(off_page)}", output)
        self.assertEqual(self.run_main("check-pack", "--force")[0], 1)

    def test_verify_fails_when_the_page_has_changed_since_packing(self) -> None:
        self.pack()
        self.write_verdicts()
        page = self.dist / "chapters" / "g" / "s" / "index.html"
        page.write_text(page_html(self.items[0]).replace(NEW, "Widgets were retired."))
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage is not on g/s", output)

    def test_verify_fails_on_a_missing_verdict_or_an_unpacked_entry(self) -> None:
        self.pack()
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertEqual(output.count("no verdict"), 2)
        (self.out / "keys" / "batch-1.json").unlink()
        self.assertIn("B1: no statement was packed", self.run_main("verify")[1])

    def test_duplicate_and_malformed_rows_exit_2(self) -> None:
        self.pack()
        self.write_verdicts()
        verdicts = self.out / "check" / "batch-1" / "verdicts.json"
        rows = json.loads(verdicts.read_text())
        cases = {
            "duplicate id 'T01'": (verdicts, json.dumps(rows + [rows[0]])),
            "expected an object per row, found str": (verdicts, json.dumps(rows + ["T03"])),
            "a row has no string id": (verdicts, json.dumps(rows + [{"verdict": "supported"}])),
        }
        for message, (path, text) in cases.items():
            with self.subTest(message):
                path.write_text(text)
                code, output = self.run_main("verify")
                self.assertEqual(code, 2)
                self.assertIn(message, output)
        verdicts.write_text(json.dumps(rows))
        (self.out / "find" / "batch-2").mkdir()
        stale = self.out / "find" / "batch-2" / "found.json"
        stale.write_text(json.dumps([{"id": "B1", "page": "g/s", "quote": SECOND}]))
        for command in ("check-pack", "verify"):
            with self.subTest(command):
                code, output = self.run_main(command, "--force")
                self.assertEqual(code, 2)
                self.assertIn("duplicate id 'B1' (first in", output)

    def test_verify_with_no_entries_raises(self) -> None:
        with self.assertRaisesRegex(ValueError, "at least one entry"):
            bc.verify([], self.out, self.dist, self.demos, [self.manifest])

    def test_entries_option_rejects_unknown_ids_and_an_empty_list(self) -> None:
        for value, message in (("B9", "not in the spec"), (",", "names no id"), ("", "no id")):
            with self.subTest(value=value):
                code, output = self.run_main("verify", "--entries", value)
                self.assertEqual(code, 2)
                self.assertIn(message, output)

    def test_a_source_shipped_in_a_script_keeps_its_text(self) -> None:
        body = "Widgets are still sold. " * 200
        page = f"<html><body><p>Menu</p><script>var page = `{body}`;</script></body></html>"
        (self.root / "cache" / "B1.html").write_text(page, encoding="utf-8")
        self.assertIn("Widgets are still sold.", bc.source_text("https://e.x/w", [self.manifest]))
        self.assertNotIn("Widgets", bc.html_text(page, main_only=False))

    def test_unreadable_input_exits_2(self) -> None:
        self.spec.write_text("entries:\n- {id: B1}\n")
        code, output = self.run_main("find-pack")
        self.assertEqual(code, 2)
        self.assertIn("lacks", output)

    def test_spec_values_of_the_wrong_type_exit_2(self) -> None:
        cases = {
            "has id 7; expected a non-empty string": {"id": 7},
            "has topic ''; expected a non-empty string": {"topic": ""},
            "has sources 'https://e.x/w'; expected a non-empty list": {"sources": "https://e.x/w"},
            "has sources []; expected a non-empty list": {"sources": []},
            "sources that are not https URLs: ['http://e.x/w']": {"sources": ["http://e.x/w"]},
            "has pages 'g/s'; expected a non-empty list": {"pages": "g/s"},
            "has demos 'd.json'; expected a list of strings": {"demos": "d.json"},
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.spec.write_text(yaml.safe_dump({"entries": [{**self.entry, **change}]}))
                code, output = self.run_main("find-pack")
                self.assertEqual(code, 2)
                self.assertIn(message, output)

    def test_a_missing_built_page_names_drafts(self) -> None:
        self.entries[0] = {**self.entry, "pages": ["g/draft"]}
        self.write_spec()
        code, output = self.run_main("find-pack")
        self.assertEqual(code, 2)
        self.assertIn("run npm run build (a draft chapter, one with draft: true", output)

    def test_null_or_non_string_fields_count_as_missing(self) -> None:
        self.run_main("find-pack")
        for field, value in (("quote", None), ("page", None), ("quote", ["x"])):
            with self.subTest(field=field, value=value):
                self.write_found({"B1": {field: value}})
                code, output = self.run_main("check-pack")
                self.assertEqual(code, 1)
                self.assertIn(f"B1: the finder's row has no {field} (found {value!r})", output)
        self.write_found()
        self.assertEqual(self.run_main("check-pack")[0], 0)
        cases = {
            "unknown verdict None": {"verdict": None},
            "the verdict has no quote (found None)": {"quote": None},
            "source None is not one of the statement's sources": {"source": None},
        }
        for message, row in cases.items():
            with self.subTest(message):
                self.write_verdicts(overrides={("B1", "old"): row})
                code, output = self.run_main("verify")
                self.assertEqual(code, 1)
                self.assertIn(message, output)

    def test_the_checker_sees_asterisks_and_backticks(self) -> None:
        claim = "Widgets cost O(n*d) per `*.py` file in 2025."
        self.entries[0] = {**self.entry, "old_claim": claim}
        self.write_spec()
        self.pack()
        statements = (self.out / "check" / "batch-1" / "statements.md").read_text()
        self.assertIn(f"> {claim}\n", statements)
        self.write_verdicts()
        code, output = self.run_main("verify")
        self.assertEqual(code, 0, output)

    def test_script_comparisons_and_self_closing_svgs_lose_no_text(self) -> None:
        body = "for (i = 0; i<n && m>0; i++) {} Widgets are still sold. " * 100
        page = f"<html><body><p>Menu</p><script>var page = `{body}`;</script></body></html>"
        (self.root / "cache" / "B1.html").write_text(page, encoding="utf-8")
        text = bc.source_text("https://e.x/w", [self.manifest])
        self.assertIn("i<n && m>0; i++) {} Widgets are still sold.", text)
        svg = "<main><p>A</p><svg viewBox='0 0 1 1'/><p>B</p><svg><path/></svg><p>C</p></main>"
        self.assertEqual(bc.html_text(svg), "A\nB\nC")

    def test_a_markdown_source_that_mentions_tags_is_kept_whole(self) -> None:
        markdown = "# Widgets\n\n<!-- canary GUID 1234 -->\n<div>Widgets are still sold.</div>\n"
        cached = self.root / "cache" / "B1.html"
        cached.write_text(markdown, encoding="utf-8")
        self.assertEqual(bc.source_text("https://e.x/w", [self.manifest]), markdown)
        page = "<!-- saved -->\n<!DOCTYPE html><html><body><p>Widgets are sold.</p></body></html>"
        cached.write_text(page, encoding="utf-8")
        self.assertEqual(bc.source_text("https://e.x/w", [self.manifest]), "Widgets are sold.")

    def test_a_checker_quote_cannot_lean_on_the_url_header(self) -> None:
        self.pack()
        self.write_verdicts({"old": ("contradicted", f"URL: https://e.x/w {LISTS}")})
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("the quoted passage is not on S1.txt", output)

    def test_spec_and_adjudication_files_of_the_wrong_shape_exit_2(self) -> None:
        self.spec.write_text("- id: B1\n")
        code, output = self.run_main("find-pack")
        self.assertEqual(code, 2)
        self.assertIn("expected a mapping with an entries list, found list", output)
        self.write_spec()
        ruling = self.adjudication("just a sentence")
        code, output = self.run_main("verify", "--adjudication", str(ruling))
        self.assertEqual(code, 2)
        self.assertIn("an adjudication is a str, not a mapping", output)

    def test_a_nested_demo_is_copied_and_a_demo_outside_its_folder_is_refused(self) -> None:
        (self.demos / "sub").mkdir()
        shutil.copy(self.demos / "d.json", self.demos / "sub" / "d.json")
        self.entries[0] = {**self.entry, "demos": ["sub/d.json"]}
        self.write_spec()
        self.assertEqual(self.run_main("find-pack")[0], 0)
        self.assertTrue((self.out / "find" / "batch-1" / "demos" / "sub" / "d.json").is_file())
        self.write_found({"B1": {"quote": DEMO, "page": "sub/d.json"}})
        self.assertEqual(self.run_main("check-pack")[0], 0)
        self.entries[0] = {**self.entry, "demos": ["../d.json"]}
        self.write_spec()
        code, output = self.run_main("find-pack", "--force")
        self.assertEqual(code, 2)
        self.assertIn("has demos that leave their folder: ['../d.json']", output)

    def test_an_adjudication_binds_to_the_statement_it_accepts(self) -> None:
        self.pack()
        self.write_verdicts({"old": ("contradicted", SOLD), "new": ("partly supported", LISTS)})
        digest = bc.statement_hash(NEW)
        unbound = self.adjudication("{id: B1, accepted_because: the page's own}")
        code, output = self.run_main("verify", "--adjudication", str(unbound))
        self.assertEqual(code, 1)
        self.assertIn(f"has no statement_sha256; the statement hashes to {digest}", output)
        zeros = "0" * 64
        wrong = self.adjudication(f"{{id: B1, accepted_because: x, statement_sha256: '{zeros}'}}")
        code, output = self.run_main("verify", "--adjudication", str(wrong))
        self.assertEqual(code, 1)
        self.assertIn(f"statement_sha256 is {zeros}; the statement hashes to {digest}", output)
        bound = self.adjudication(self.ruling("new", "the page's own", NEW))
        self.assertEqual(self.run_main("verify", "--adjudication", str(bound))[0], 0)
        self.write_verdicts(
            {"old": ("contradicted", SOLD), "new": ("partly supported", LISTS)},
            overrides={("B1", "new"): {"reason": "  "}},
        )
        code, output = self.run_main("verify", "--adjudication", str(bound))
        self.assertEqual(code, 1)
        self.assertIn(
            "judged 'partly supported' with no reason, so no adjudication applies", output
        )
        self.run_main("find-pack", "--force")
        self.write_found({"B1": {"quote": SECOND}})
        self.assertEqual(self.run_main("check-pack", "--force")[0], 0)
        self.write_verdicts({"old": ("contradicted", SOLD), "new": ("partly supported", LISTS)})
        code, output = self.run_main("verify", "--adjudication", str(bound))
        self.assertEqual(code, 1)
        self.assertIn(f"the statement hashes to {bc.statement_hash(SECOND)}", output)

    def test_the_old_claim_on_any_listed_page_or_true_demo_field_fails(self) -> None:
        second = self.dist / "chapters" / "g" / "s2"
        second.mkdir(parents=True)
        (second / "index.html").write_text(f"<main><p>As before: {OLD}</p></main>")
        self.entries[0] = {**self.entry, "pages": ["g/s", "g/s2"]}
        self.write_spec()
        self.run_main("find-pack")
        self.write_found()
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 1)
        self.assertIn("B1: the old claim is still on g/s2", output)
        (second / "index.html").write_text("<main><p>Nothing to see.</p></main>")
        self.assertEqual(self.run_main("check-pack")[0], 0)
        self.write_verdicts()
        self.assertEqual(self.run_main("verify")[0], 0)
        quiz = {
            "items": [{"prompt": "Are widgets sold?", "candidates": [NEW, OLD], "correct": NEW}]
        }
        (self.demos / "d.json").write_text(json.dumps(quiz))
        self.assertEqual(self.run_main("verify")[0], 0, "a wrong candidate may state it")
        quiz["items"][0]["explanation"] = OLD
        (self.demos / "d.json").write_text(json.dumps(quiz))
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B1: the old claim is still in d.json", output)
        (second / "index.html").unlink()
        self.assertEqual(self.run_main("verify")[0], 2)

    def test_quotes_must_not_start_or_end_inside_a_word(self) -> None:
        page = self.dist / "chapters" / "g" / "s" / "index.html"
        page.write_text(
            page_html(self.items[0]).replace(SECOND, "So 95% of widgets sold last year.")
        )
        self.run_main("find-pack")
        self.write_found({"B1": {"quote": "5% of widgets sold last year."}})
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage is not on g/s", output)
        self.write_found()
        self.assertEqual(self.run_main("check-pack")[0], 0)
        self.write_verdicts({"old": ("contradicted", "he 2026 catalogue lists three widgets.")})
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B1 (old, ", output)
        self.assertIn("the quoted passage is not on S1.txt", output)

    def test_a_demo_counts_only_what_a_reader_is_told_is_true(self) -> None:
        wrong = "Widgets were withdrawn from every catalogue in 2025."
        quiz = {"items": [{"prompt": "p", "candidates": [DEMO, wrong], "correct": DEMO}]}
        (self.demos / "d.json").write_text(json.dumps(quiz))
        self.run_main("find-pack")
        self.write_found({"B1": {"quote": wrong, "page": "d.json"}})
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 1)
        self.assertIn("B1: the passage is not in d.json", output)
        self.write_found({"B1": {"quote": DEMO, "page": "d.json"}})
        self.assertEqual(self.run_main("check-pack")[0], 0)

    def test_a_failed_pack_leaves_the_old_packet_whole(self) -> None:
        self.pack()
        self.write_verdicts()
        page = self.dist / "chapters" / "g" / "s" / "index.html"
        saved = page.read_text()
        page.unlink()
        code, output = self.run_main("find-pack", "--force")
        self.assertEqual(code, 2)
        self.assertIn("no built page for g/s", output)
        self.assertTrue((self.out / "find" / "batch-1" / "found.json").is_file())
        page.write_text(saved)
        (self.root / "cache" / "B1.html").unlink()
        code, output = self.run_main("check-pack", "--force")
        self.assertEqual(code, 2)
        self.assertTrue((self.out / "check" / "batch-1" / "verdicts.json").is_file())
        self.assertTrue((self.out / "keys" / "batch-1.json").is_file())
        self.assertEqual([p.name for p in self.out.iterdir() if p.name.startswith(".")], [])

    def test_paths_that_resolve_outside_their_folder_are_refused(self) -> None:
        outside = self.root / "elsewhere"
        (outside / "s").mkdir(parents=True)
        (outside / "secret.json").write_text(json.dumps({"x": DEMO}))
        (outside / "s" / "index.html").write_text(page_html(self.items[0]))
        (self.demos / "link.json").symlink_to(outside / "secret.json")
        (self.dist / "chapters" / "evil").symlink_to(outside, target_is_directory=True)
        for change, message in (
            ({"demos": ["link.json"]}, "link.json resolves outside"),
            ({"pages": ["evil/s"]}, "chapters/evil/s/index.html resolves outside"),
        ):
            with self.subTest(message):
                self.entries[0] = {**self.entry, **change}
                self.write_spec()
                code, output = self.run_main("find-pack", "--force")
                self.assertEqual(code, 2)
                self.assertIn(message, output)


class TwoEntryTests(Fixture):
    N = 2

    def own_source(self, eid: str) -> str:
        """Return the source id that entry *eid*'s statements name."""
        tid = next(t for t, k in self.key().items() if k["entry"] == eid)
        return self.statements()[tid][1][0]

    def test_checker_packet_does_not_say_which_statement_is_old(self) -> None:
        self.build(6)
        self.pack()
        folder = self.out / "check" / "batch-1"
        files = [p for p in folder.rglob("*") if p.is_file()]
        packet = "".join(p.read_text() for p in files)
        for t in self.items:
            self.assertIn(t["old"], packet)
            self.assertIn(t["new"], packet)
            for secret in (rf"\b{t['id']}\b", t["correction"], re.escape(t["topic"])):
                self.assertIsNone(re.search(secret, packet, re.I), secret)
        for secret in (r"\bold\b", r"\bnew\b"):
            self.assertIsNone(re.search(secret, packet, re.I), secret)
        self.assertFalse(any("key" in p.name for p in files))
        order = {(k["entry"], k["kind"]): tid for tid, k in self.key().items()}
        old_first = [order[(t["id"], "old")] < order[(t["id"], "new")] for t in self.items]
        self.assertIn(False, old_first, "every old claim precedes its passage: no shuffle")
        self.assertIn(True, old_first)

    def test_entries_option_limits_every_command(self) -> None:
        self.assertEqual(self.run_main("find-pack", "--entries", "B1")[0], 0)
        questions = (self.out / "find" / "batch-1" / "questions.md").read_text()
        self.assertIn("Are widgets still sold?", questions)
        self.assertNotIn("gadgets", questions)
        self.assertFalse((self.out / "find" / "batch-1" / "pages" / "g__p2.txt").exists())
        self.write_found(ids=["B1"])
        code, output = self.run_main("check-pack", "--entries", "B1")
        self.assertEqual(code, 0, output)
        statements = (self.out / "check" / "batch-1" / "statements.md").read_text()
        self.assertIn(OLD, statements)
        self.assertNotIn("Gadgets", statements)
        self.assertEqual({k["entry"] for k in self.key().values()}, {"B1"})
        self.write_verdicts()
        code, output = self.run_main("verify", "--entries", "B1")
        self.assertEqual(code, 0, output)
        self.assertIn("1/1 corrections pass", output)
        self.assertNotIn("B2", output)
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B2: the finder returned no passage", output)

    def test_verify_skips_keys_of_entries_outside_the_run(self) -> None:
        self.pack()
        wrong = {"verdict": "supported", "quote": self.items[1]["sold"]}
        self.write_verdicts(overrides={("B2", "old"): wrong})
        run = (self.out, self.dist, self.demos, [self.manifest])
        self.assertEqual(bc.verify([self.entry], *run), ([], set()))
        label = f"B2 (old, {self.tid('B2', 'old')})"
        problem = ("B2", f"{label}: the old claim was judged 'supported'")
        self.assertEqual(bc.verify(self.entries, *run).problems, [problem])
        code, output = self.run_main("verify", "--entries", "B1")
        self.assertEqual(code, 0, output)
        self.assertNotIn("B2", output)
        self.assertIn(problem[1], self.run_main("verify")[1])

    def tid(self, eid: str, kind: str) -> str:
        return next(t for t, k in self.key().items() if (k["entry"], k["kind"]) == (eid, kind))

    def test_verify_rejects_a_tampered_source_file(self) -> None:
        self.pack()
        self.write_verdicts()
        source = self.out / "check" / "batch-1" / "sources" / f"{self.own_source('B1')}.txt"
        source.write_text(source.read_text() + "Widgets were retired in 2025, the maker said.\n")
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("is not what the cache holds for https://e.x/w", output)
        self.assertIn("1/2 corrections pass", output)

    def test_verify_rejects_a_sources_line_that_names_no_source_id(self) -> None:
        self.pack()
        self.write_verdicts()
        path = self.out / "check" / "batch-1" / "statements.md"
        sid = self.own_source("B1")
        path.write_text(path.read_text().replace(f"`sources/{sid}.txt`", "`sources/../x.txt`"))
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("the statement names ['../x'], which are not source ids", output)

    def test_verify_fails_when_the_spec_sources_changed_since_packing(self) -> None:
        self.pack()
        self.write_verdicts()
        self.entries[0] = {**self.entry, "sources": ["https://e.x/w", "https://e.x/added"]}
        self.write_spec()
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn(
            "the statement's sources ['https://e.x/w'] are not the spec's"
            " ['https://e.x/added', 'https://e.x/w']",
            output,
        )

    def test_verify_fails_when_a_statement_changed_since_packing(self) -> None:
        self.pack()
        self.write_verdicts()
        self.write_found({"B1": {"quote": SECOND}})
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B1 (new, ", output)
        self.assertIn("the packed statement is not the passage in found.json", output)
        self.write_found()
        path = self.out / "check" / "batch-1" / "statements.md"
        path.write_text(path.read_text().replace(OLD, "Widgets were retired in 2024."))
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("the packed statement is not the entry's old claim", output)

    def test_a_verdict_must_cite_one_of_its_statements_sources(self) -> None:
        self.pack()
        b2 = self.items[1]
        other = {"source": self.own_source("B2"), "quote": b2["sold"]}
        own = self.own_source("B1")
        for row in (other, {"source": "../../../find/batch-1/pages/g__s", "quote": NEW}):
            with self.subTest(source=row["source"]):
                self.write_verdicts(overrides={("B1", "old"): row})
                code, output = self.run_main("verify")
                self.assertEqual(code, 1)
                self.assertIn(
                    f"source {row['source']!r} is not one of the statement's sources ['{own}']",
                    output,
                )

    def test_each_entry_needs_exactly_one_old_and_one_new_statement(self) -> None:
        self.pack()
        self.write_verdicts()
        keys = self.out / "keys" / "batch-1.json"
        flipped = self.key()
        flipped[self.tid("B2", "new")]["kind"] = "old"
        keys.write_text(json.dumps(flipped))
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        self.assertIn("B2: 2 old and 0 new statements were packed", output)
        self.pack("--force")
        self.write_verdicts()
        shutil.copy(keys, self.out / "keys" / "batch-2.json")
        shutil.copytree(self.out / "check" / "batch-1", self.out / "check" / "batch-2")
        code, output = self.run_main("verify")
        self.assertEqual(code, 1)
        for eid in ("B1", "B2"):
            self.assertIn(f"{eid}: 2 old and 2 new statements were packed", output)

    def test_pack_commands_clear_stale_batches_and_keep_agent_output(self) -> None:
        find = self.out / "find"
        self.assertEqual(self.run_main("find-pack", "--batch-size", "1")[0], 0)
        self.assertTrue((find / "batch-2").is_dir())
        self.assertEqual(self.run_main("find-pack", "--entries", "B1")[0], 0)
        self.assertEqual(sorted(p.name for p in find.iterdir()), ["batch-1"])
        self.write_found(ids=["B1"])
        code, output = self.run_main("find-pack")
        self.assertEqual(code, 2)
        self.assertIn("found.json); this command deletes the whole of", output)
        self.assertIn("pass --force", output)
        self.assertTrue((find / "batch-1" / "found.json").is_file())
        code, output = self.run_main("find-pack", "--force")
        self.assertEqual(code, 0, output)
        self.assertIn("--force: deleting", output)
        self.assertFalse((find / "batch-1" / "found.json").exists())
        self.write_found()
        self.assertEqual(self.run_main("check-pack", "--batch-size", "1")[0], 0)
        self.assertEqual(self.run_main("check-pack", "--entries", "B1")[0], 0)
        for tree in ("check", "keys"):
            names = sorted(p.name for p in (self.out / tree).iterdir())
            self.assertEqual(names, ["batch-1" if tree == "check" else "batch-1.json"], tree)
        self.write_verdicts()
        code, output = self.run_main("check-pack")
        self.assertEqual(code, 2)
        self.assertIn("verdicts.json)", output)
        self.assertIn(f"{self.out / 'check'}, {self.out / 'keys'}", output)
        self.assertTrue((self.out / "check" / "batch-1" / "verdicts.json").is_file())
        self.assertEqual(self.run_main("check-pack", "--force")[0], 0)
        self.assertFalse((self.out / "check" / "batch-1" / "verdicts.json").exists())

    def test_verify_reads_no_verdicts_of_a_batch_outside_the_run(self) -> None:
        self.pack("--batch-size", "1")
        b1 = next(n for n in (1, 2) if any(k["entry"] == "B1" for k in self.key(n).values()))
        self.write_verdicts(batch=b1)
        other = self.out / "check" / f"batch-{3 - b1}" / "verdicts.json"
        other.write_text('[{"id": "T01", "verdict": ')
        code, output = self.run_main("verify", "--entries", "B1")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.run_main("verify")[0], 2)


if __name__ == "__main__":
    unittest.main()
