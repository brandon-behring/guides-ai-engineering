"""Tests for build_ledger.py against a throwaway cache.

BuildTests run research_toolkit's build_excerpt_anchor.py and skip without it. CI has no
research_toolkit on purpose (.github/workflows/fact-lint.yml): they run locally, in the acceptance
gate. Every other test here needs only PyYAML and runs in CI.

Run: python3 -m unittest discover -s scripts/research -v
"""

from __future__ import annotations

import contextlib
import doctest
import hashlib
import io
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_ledger as bl  # noqa: E402

PAGE = "<p>Intro.</p> <p>The <code>temperature</code> parameter is removed.</p> <p>Twice: X. X.</p>"
# Multi-byte characters before and inside the excerpt, so byte and character offsets differ.
UNICODE_PAGE = (
    "<p>Caf\u00e9 \u2014 r\u00e9sum\u00e9 \U0001f600.</p><p>Na\u00efve \u201cquotes\u201d stay.</p>"
)
SKIP_REASON = (
    f"research_toolkit not found at {bl.TOOLKIT}; CI has none on purpose "
    "(.github/workflows/fact-lint.yml), and these run locally in the acceptance gate"
)


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(bl, optionflags=doctest.ELLIPSIS))
    return tests


def make_folder(claims: list[dict], page: str = PAGE) -> tempfile.TemporaryDirectory:
    """Create a ledger folder with one cached page at https://example.com/a and *claims*.

    The folder also holds ``content/g/01.mdx``, the chapter :func:`claim` names.
    """
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    digest = hashlib.sha256(page.encode()).hexdigest()
    (root / "cache/text/sha256").mkdir(parents=True)
    (root / f"cache/text/sha256/{digest}.txt").write_text(page, encoding="utf-8")
    (root / "content/g").mkdir(parents=True)
    (root / "content/g/01.mdx").write_text("", encoding="utf-8")
    manifest = {
        "schema_version": 2,
        "cache_root": str(root / "cache"),
        "entries": [
            {
                "cache_id": f"cache_{digest[:16]}",
                "source_url": "https://example.com/a",
                "fetched_at": "2026-12-07",
                "text_path": f"text/sha256/{digest}.txt",
            }
        ],
    }
    (root / "cache_manifest.yml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    write_claims(root, claims)
    return tmp


def write_claims(root: Path, claims: list, name: str = "claims.yml") -> Path:
    """Write a claims file holding *claims* under *root*; return its path."""
    doc = {"schema_version": 1, "topic": "t", "claims": claims}
    (root / name).write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    return root / name


def edit_manifest(root: Path, change) -> dict:
    """Apply *change* to the folder's cache manifest (a dict), write it back and return it."""
    path = root / "cache_manifest.yml"
    manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(manifest)
    path.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    return manifest


def claim(cid: str, excerpt: str, url: str = "https://example.com/a", **extra) -> dict:
    """Return one claim with a single piece of evidence."""
    ev = {"url": url, "excerpt": excerpt, "source_type": "api", "source_quality": "official"}
    ev.update(extra)
    return {
        "id": cid,
        "text": f"Text of {cid}.",
        "family": "f",
        "chapters": ["g/01"],
        "evidence": [ev],
    }


def run_main(*args: str) -> tuple[int, str, str]:
    """Run bl.main with *args*; return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = bl.main(list(args))
    return code, out.getvalue(), err.getvalue()


@unittest.skipUnless(bl.TOOLKIT.is_file(), SKIP_REASON)
class BuildTests(unittest.TestCase):
    def test_anchors_verbatim_excerpt_including_inline_markup(self) -> None:
        excerpt = "The <code>temperature</code> parameter is removed."
        with make_folder([claim("claim_a", excerpt)]) as tmp:
            ledger, records = bl.build(Path(tmp), "2026-12-07")
            text = (Path(tmp) / "cache").rglob("*.txt").__next__().read_bytes()
        (entry,) = ledger["entries"]
        start, end = entry["supports"][0]["excerpt_anchor"]["text_path_offset"]
        self.assertEqual(text[start:end].decode(), excerpt)
        self.assertEqual(entry["supports"][0]["extraction_method"], "verbatim_match")
        self.assertEqual(
            records[0],
            {
                "record_type": "claim",
                "id": "claim_a",
                "text": "Text of claim_a.",
                "topic": "t",
                "family": "f",
                "chapters": ["g/01"],
            },
        )

    def test_offsets_are_bytes_and_the_hash_is_of_the_span(self) -> None:
        # g4.1: on an ASCII page, character offsets would pass for byte offsets.
        excerpt = "r\u00e9sum\u00e9 \U0001f600.</p><p>Na\u00efve \u201cquotes\u201d"
        with make_folder([claim("claim_a", excerpt)], page=UNICODE_PAGE) as tmp:
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        anchor = ledger["entries"][0]["supports"][0]["excerpt_anchor"]
        start, end = anchor["text_path_offset"]
        data = UNICODE_PAGE.encode("utf-8")
        self.assertNotEqual(start, UNICODE_PAGE.find(excerpt))
        self.assertEqual(data[start:end], excerpt.encode("utf-8"))
        self.assertEqual(anchor["sha256_of_span"], hashlib.sha256(data[start:end]).hexdigest())

    def test_same_excerpt_for_two_claims_is_one_entry_with_two_links(self) -> None:
        excerpt = "The <code>temperature</code> parameter is removed."
        with make_folder([claim("claim_a", excerpt), claim("claim_b", excerpt)]) as tmp:
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        self.assertEqual(len(ledger["entries"]), 1)
        self.assertEqual(
            [s["claim_id"] for s in ledger["entries"][0]["supports"]], ["claim_a", "claim_b"]
        )

    def test_repeated_text_needs_an_occurrence_and_each_one_anchors_its_own_span(self) -> None:
        # g4.2: the occurrence must reach the toolkit; only the offset tells the two "X." apart.
        with make_folder([claim("claim_a", "X.")]) as tmp:
            with self.assertRaisesRegex(ValueError, "matches 2 spans"):
                bl.build(Path(tmp), "2026-12-07")
        data = PAGE.encode("utf-8")
        for which, start in ((1, data.find(b"X.")), (2, data.rfind(b"X."))):
            with self.subTest(occurrence=which):
                with make_folder([claim("claim_a", "X.", occurrence=which)]) as tmp:
                    ledger, _ = bl.build(Path(tmp), "2026-12-07")
                (entry,) = ledger["entries"]
                offset = entry["supports"][0]["excerpt_anchor"]["text_path_offset"]
                self.assertEqual(offset, [start, start + 2])

    def test_excerpt_starting_with_a_dash_is_not_read_as_an_option(self) -> None:
        # g4.25: "--excerpt --force" made the toolkit's argparse read --force as an option (and
        # "-5%" too, before Python 3.14).
        page = "<p>Rates fell -5% today; pass --force to skip.</p>"
        claims = [claim("claim_a", "-5%"), claim("claim_b", "--force")]
        with make_folder(claims, page=page) as tmp:
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        self.assertEqual([e["excerpt"] for e in ledger["entries"]], ["-5%", "--force"])

    def test_every_problem_is_reported_and_nothing_built(self) -> None:
        claims = [
            claim("claim_a", "not on the page"),
            claim("claim_b", "Intro.", url="https://example.com/uncached"),
        ]
        with make_folder(claims) as tmp:
            with self.assertRaises(ValueError) as ctx:
                bl.build(Path(tmp), "2026-12-07")
        self.assertIn("claim_a", str(ctx.exception))
        self.assertIn("not in cache_manifest.yml", str(ctx.exception))

    def test_main_writes_ledger_and_claim_graph_without_yaml_aliases(self) -> None:
        # g4.18: supports sharing one anchor were written as &id001 / *id001.
        claims = [claim("claim_a", "Intro."), claim("claim_b", "Intro.")]
        with make_folder(claims) as tmp:
            code, _, _ = run_main(tmp, "--date", "2026-12-07", "--content-root", f"{tmp}/content")
            text = (Path(tmp) / "evidence_ledger.yml").read_text()
            graph = [
                json.loads(x) for x in (Path(tmp) / "claim_graph.jsonl").read_text().splitlines()
            ]
        ledger = yaml.safe_load(text)
        self.assertEqual(code, 0)
        self.assertEqual(ledger["schema_version"], 3)
        self.assertEqual(ledger["entries"][0]["evidence_id"], "ev_t_0001")
        self.assertEqual(graph[0]["id"], "claim_a")
        self.assertNotRegex(text, r"[&*]id\d")
        self.assertEqual(text.count("sha256_of_span:"), 2)

    def test_unknown_chapter_is_a_problem_when_content_root_given(self) -> None:
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            content = Path(tmp) / "elsewhere"
            (content / "g").mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, "chapter g/01 has no file"):
                bl.build(Path(tmp), "2026-12-07", content)
            (content / "g" / "01.mdx").write_text("", encoding="utf-8")
            ledger, _ = bl.build(Path(tmp), "2026-12-07", content)
        self.assertEqual(len(ledger["entries"]), 1)

    def test_check_mode_uses_staging_manifest_and_rejects_repeated_ids(self) -> None:
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            root = Path(tmp)
            page = "<p>Staged page text.</p>"
            digest = hashlib.sha256(page.encode()).hexdigest()
            (root / f"cache/text/sha256/{digest}.txt").write_text(page, encoding="utf-8")
            staging = {
                "schema_version": 2,
                "cache_root": str(root / "cache"),
                "entries": [
                    {
                        "cache_id": f"cache_{digest[:16]}",
                        "source_url": "https://example.com/b",
                        "fetched_at": "2026-12-07",
                        "text_path": f"text/sha256/{digest}.txt",
                    }
                ],
            }
            (root / "staging.yml").write_text(yaml.safe_dump(staging), encoding="utf-8")
            good = [
                claim("claim_b", "Staged page text.", url="https://example.com/b"),
                claim("claim_c", "Intro."),
            ]
            write_claims(root, good, "good.yml")
            write_claims(root, [claim("claim_a", "Intro.")], "bad.yml")
            before = sorted(p.name for p in root.iterdir())
            content = ["--content-root", str(root / "content")]
            ok = run_main(
                tmp,
                "--check",
                str(root / "good.yml"),
                "--extra-manifest",
                str(root / "staging.yml"),
                *content,
            )
            no_extra = run_main(tmp, "--check", str(root / "good.yml"), *content)
            clash = run_main(tmp, "--check", str(root / "bad.yml"), *content)
            after = sorted(p.name for p in root.iterdir())
        self.assertEqual((ok[0], no_extra[0], clash[0]), (0, 2, 2))
        self.assertIn("2 claims, 2 evidence entries", ok[1])
        self.assertIn("not in cache_manifest.yml", no_extra[2])
        self.assertIn("ids already in claims.yml: claim_a", clash[2])
        self.assertEqual(before, after)

    def test_a_whitespace_only_match_is_named_and_refused_in_check_mode(self) -> None:
        # codex#3: the toolkit matched "The system achieves" to "The  system\n  achieves", and the
        # ledger stored an excerpt that its hash did not cover. claims.yml already holds two such
        # excerpts, so a build warns; a staging check refuses new ones.
        page = "<p>The  system\n  achieves 90%.</p>"
        with make_folder([claim("claim_a", "The system achieves")], page=page) as tmp:
            root = Path(tmp)
            content = ["--content-root", f"{tmp}/content"]
            built = run_main(tmp, *content)
            write_claims(root, [claim("claim_b", "The system achieves")], "staged.yml")
            checked = run_main(tmp, "--check", str(root / "staged.yml"), *content)
            write_claims(root, [claim("claim_a", "The  system\n  achieves")])
            exact = run_main(tmp, *content)
        self.assertEqual((built[0], checked[0], exact[0]), (0, 2, 0))
        message = "ev_t_0001 (claim_a): the excerpt is not the bytes its anchor [3, 25] hashes"
        self.assertIn(f"build-ledger: warning: {message}", built[2])
        self.assertIn("(claim_b): the excerpt is not the bytes its anchor", checked[2])
        self.assertNotIn("warning", exact[2])

    def test_rights_status_comes_from_the_capture(self) -> None:
        # codex#10: every entry was labelled private_use, whatever the capture recorded.
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            edit_manifest(Path(tmp), lambda m: m["entries"][0].update(rights_status="restricted"))
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        self.assertEqual(ledger["entries"][0]["rights_status"], "restricted")

    def test_a_cache_id_starting_with_a_dash_is_passed_whole(self) -> None:
        # gemini#3: "--cache-id" and its value went as two argv items.
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            edit_manifest(Path(tmp), lambda m: m["entries"][0].update(cache_id="-c1"))
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        self.assertEqual(ledger["entries"][0]["cache_ids"], ["-c1"])

    def test_a_revisit_anchors_against_the_capture_it_refers_to(self) -> None:
        # codex#7: the newest record was a revisit without text_path, which the toolkit cannot read.
        def add_revisit(manifest: dict) -> None:
            capture = manifest["entries"][0]
            manifest["entries"].append(
                {
                    "cache_id": "cache_revisit",
                    "source_url": capture["source_url"],
                    "fetched_at": "2026-12-08",
                    "record_type": "revisit",
                    "refers_to_cache_id": capture["cache_id"],
                    "revisit_profile": "server-not-modified",
                }
            )

        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            capture_id = edit_manifest(Path(tmp), add_revisit)["entries"][0]["cache_id"]
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        entry = ledger["entries"][0]
        self.assertEqual(entry["cache_ids"], [capture_id])
        self.assertEqual(entry["supports"][0]["excerpt_anchor"]["cache_id"], capture_id)

    def test_check_mode_reads_a_relative_cache_root_from_its_manifest(self) -> None:
        # codex#8: the merged manifest, written to a temporary folder, read "./cache" from there.
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            root = Path(tmp)
            edit_manifest(root, lambda m: m.update(cache_root="./cache"))
            write_claims(root, [claim("claim_b", "Intro.")], "staged.yml")
            ledger, _ = bl.build(root, "2026-12-07")
            code, _, err = run_main(
                tmp, "--check", str(root / "staged.yml"), "--content-root", f"{tmp}/content"
            )
        self.assertEqual(len(ledger["entries"]), 1)
        self.assertEqual(code, 0, err)

    def test_cache_path_agrees_with_the_toolkit(self) -> None:
        sys.path.insert(0, str(bl.TOOLKIT.parents[1]))
        try:
            from validators.v2_common import resolve_cache_path
        finally:
            sys.path.remove(str(bl.TOOLKIT.parents[1]))
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "cache").mkdir()
            (d / "cache" / "a.txt").write_text("", encoding="utf-8")
            (d / "b.txt").write_text("", encoding="utf-8")
            manifest = d / "m.yml"
            cases = [
                ("a.txt", "cache"),
                ("b.txt", "cache"),
                ("missing.txt", "./cache"),
                ("a.txt", None),
                ("/abs/x.txt", "cache"),
                ("a.txt", str(d / "cache")),
            ]
            for text_path, root in cases:
                with self.subTest(text_path=text_path, root=root):
                    self.assertEqual(
                        bl.cache_path(text_path, manifest, root),
                        resolve_cache_path(text_path, manifest_path=manifest, cache_root=root),
                    )


class ClaimsFileTests(unittest.TestCase):
    def check(self, claims: object, message: str) -> None:
        """Assert that a claims file holding *claims* is refused with *message*."""
        with make_folder([]) as tmp:
            write_claims(Path(tmp), claims)
            with self.assertRaisesRegex(ValueError, message):
                bl.load_claims(Path(tmp) / "claims.yml")

    def test_shape_errors(self) -> None:
        self.check([claim("bad_id", "Intro.")], "starting with claim_")
        self.check([claim("claim_a", "Intro."), claim("claim_a", "Intro.")], "duplicate id")
        self.check([claim("claim_a", "Intro.", source_type="tweet")], "source_type")
        self.check([claim("claim_a", "Intro.", source_quality="vibes")], "source_quality")
        self.check([claim("claim_a", "")], "excerpt is empty")
        self.check([{"id": "claim_a", "text": "t", "evidence": []}], "no evidence")

    def test_a_claims_list_is_required(self) -> None:
        # g4.15: a missing, misspelled, empty-mapping or null claims list built an empty ledger.
        for claims in (None, {}, "claim_a"):
            with self.subTest(claims=claims):
                self.check(claims, "claims must be a list")
        with make_folder([]) as tmp:
            (Path(tmp) / "claims.yml").write_text("schema_version: 1\ntopic: t\nclaim: []\n")
            with self.assertRaisesRegex(ValueError, "claims must be a list, got nothing"):
                bl.load_claims(Path(tmp) / "claims.yml")

    def test_wrong_types_are_problems_not_crashes(self) -> None:
        # g4.15/g4.17: each of these raised AttributeError or TypeError, or passed.
        base = claim("claim_a", "Intro.")
        cases = [
            ("claim_x", "must be a mapping"),
            (dict(base, text=["t"]), "text must be a string"),
            (dict(base, chapters="g/01"), "chapters must be a list"),
            ({k: v for k, v in base.items() if k != "chapters"}, "chapters must be a list"),
            (dict(base, family=3), "family must be a string"),
            (dict(base, evidence="https://example.com/a"), "evidence must be a list"),
            (dict(base, evidence=["https://example.com/a"]), r"evidence\[0\]: must be a mapping"),
            (claim("claim_a", ["Intro."]), "excerpt must be a string"),
            (claim("claim_a", "Intro.", source_type=["api"]), "source_type must be one of"),
        ]
        for bad, message in cases:
            with self.subTest(message=message):
                self.check([bad], message)

    def test_occurrence_must_be_a_positive_integer(self) -> None:
        for occurrence in (0, -1, True, "two", 1.5):
            with self.subTest(occurrence=occurrence):
                self.check([claim("claim_a", "X.", occurrence=occurrence)], "occurrence must be")
        with make_folder([claim("claim_a", "X.", occurrence=2)]) as tmp:
            self.assertEqual(len(bl.load_claims(Path(tmp) / "claims.yml")["claims"]), 1)

    def test_chapters_may_be_an_explicit_empty_list(self) -> None:
        with make_folder([dict(claim("claim_a", "Intro."), chapters=[])]) as tmp:
            self.assertEqual(bl.load_claims(Path(tmp) / "claims.yml")["claims"][0]["chapters"], [])

    def test_schema_version_true_is_not_1(self) -> None:
        # gemini#1: True == 1 in Python, so "schema_version: true" passed.
        with make_folder([]) as tmp:
            (Path(tmp) / "claims.yml").write_text("schema_version: true\ntopic: t\nclaims: []\n")
            with self.assertRaisesRegex(ValueError, "schema_version must be 1"):
                bl.load_claims(Path(tmp) / "claims.yml")

    def test_invalid_yaml_is_a_value_error(self) -> None:
        with make_folder([]) as tmp:
            (Path(tmp) / "claims.yml").write_text("claims: [\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "not valid YAML"):
                bl.load_claims(Path(tmp) / "claims.yml")


class ManifestTests(unittest.TestCase):
    def manifest(self, entries: object) -> Path:
        """Write a manifest holding *entries* to a temporary file; return its path."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "m.yml"
        path.write_text(yaml.safe_dump({"cache_root": "/c", "entries": entries}), encoding="utf-8")
        return path

    def test_entries_missing_a_field_are_problems(self) -> None:
        # g4.17: a missing fetched_at or cache_id raised KeyError, with a traceback.
        row = {
            "cache_id": "c",
            "source_url": "https://a",
            "fetched_at": "2026-12-07",
            "text_path": "t",
        }
        for field in ("cache_id", "source_url", "fetched_at", "text_path"):
            with self.subTest(field=field):
                path = self.manifest([{k: v for k, v in row.items() if k != field}])
                with self.assertRaisesRegex(ValueError, field):
                    bl.load_manifest(path)
        with self.assertRaisesRegex(ValueError, "entries must be a list"):
            bl.load_manifest(self.manifest({"c": row}))
        with self.assertRaisesRegex(ValueError, "not an ISO date"):
            bl.load_manifest(self.manifest([dict(row, fetched_at="last week")]))

    def test_newest_capture_is_chosen_by_time_not_spelling(self) -> None:
        # g4.21: as strings, "...T08:00" sorted after "... 09:00", so the older capture won.
        row = {"source_url": "https://a", "text_path": "t"}
        path = self.manifest(
            [
                dict(row, cache_id="older", fetched_at="2026-12-07T08:00:00+00:00"),
                dict(row, cache_id="newer", fetched_at="2026-12-07 09:00:00+00:00"),
            ]
        )
        self.assertEqual(bl.load_manifest(path)["https://a"]["cache_id"], "newer")

    def test_a_date_is_midnight_utc_and_ties_go_to_the_later_entry(self) -> None:
        self.assertEqual(bl.capture_time(date(2026, 12, 7)), bl.capture_time("2026-12-07T00:00Z"))
        row = {"source_url": "https://a", "text_path": "t", "fetched_at": "2026-12-07"}
        path = self.manifest([dict(row, cache_id="first"), dict(row, cache_id="second")])
        self.assertEqual(bl.load_manifest(path)["https://a"]["cache_id"], "second")


class CheckedAnchorTests(unittest.TestCase):
    GOOD = {"cache_id": "c", "text_path_offset": [3, 8], "sha256_of_span": "0f" * 32}

    def test_the_toolkit_shape_passes_unchanged(self) -> None:
        self.assertEqual(bl.checked_anchor(dict(self.GOOD), "c"), self.GOOD)

    def test_any_other_shape_is_refused(self) -> None:
        # g4.16: out.get("excerpt_anchor", out) stored whatever the toolkit printed.
        bad = [
            [self.GOOD],
            {"excerpt_anchor": self.GOOD},
            dict(self.GOOD, cache_id="other"),
            dict(self.GOOD, text_path_offset=[8, 3]),
            dict(self.GOOD, text_path_offset=[3, 3]),
            dict(self.GOOD, text_path_offset=[True, 8]),
            dict(self.GOOD, text_path_offset=[3]),
            dict(self.GOOD, sha256_of_span="0F" * 32),
            dict(self.GOOD, sha256_of_span="0f" * 31),
        ]
        for out in bad:
            with self.subTest(out=out):
                with self.assertRaisesRegex(ValueError, "no valid anchor"):
                    bl.checked_anchor(out, "c")


class LooseExcerptTests(unittest.TestCase):
    def entry(self, excerpt: str, span: bytes) -> dict:
        """Return a ledger entry storing *excerpt* whose anchor hashes *span*."""
        anchor = {
            "text_path_offset": [0, len(span)],
            "sha256_of_span": hashlib.sha256(span).hexdigest(),
        }
        supports = [{"claim_id": c, "excerpt_anchor": anchor} for c in ("claim_a", "claim_b")]
        return {"evidence_id": "ev_1", "excerpt": excerpt, "supports": supports}

    def test_an_excerpt_that_is_not_its_span_is_named(self) -> None:
        # codex#3: two current entries store a space where the cached page has a line break.
        for excerpt in ("a b c", "a  b\nc", "a b\nC"):
            with self.subTest(excerpt=excerpt):
                (found,) = bl.loose_excerpts({"entries": [self.entry(excerpt, b"a b\nc")]})
                self.assertTrue(found.startswith("ev_1 (claim_a, claim_b): the excerpt is not"))
        self.assertEqual(bl.loose_excerpts({"entries": [self.entry("a b\nc", b"a b\nc")]}), [])


class EvidenceWarningsTests(unittest.TestCase):
    def test_conflicting_metadata_and_occurrence_duplicates_are_named(self) -> None:
        # g4.20: the ledger kept the first claim's metadata and said nothing.
        claims = [
            claim("claim_a", "Intro."),
            claim("claim_b", "Intro.", source_type="blog"),
            claim("claim_c", "Intro.", occurrence=1),
            claim("claim_d", "Intro.", occurrence=1),
        ]
        warnings = bl.evidence_warnings(claims)
        self.assertEqual(len(warnings), 2, warnings)
        self.assertIn("claim_b", warnings[0])
        self.assertIn("declared blog/official here but api/official by claim_a", warnings[0])
        self.assertIn("claim_c", warnings[1])
        self.assertIn("both with occurrence: 1 and without it", warnings[1])

    def test_agreeing_claims_raise_no_warning(self) -> None:
        self.assertEqual(bl.evidence_warnings([claim("claim_a", "X."), claim("claim_b", "X.")]), [])


class MainTests(unittest.TestCase):
    def test_extra_manifest_without_check_is_refused(self) -> None:
        # g4.24: it was silently ignored by a build.
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as ctx:
            bl.main(["/nonexistent", "--extra-manifest", "/x.yml"])
        self.assertEqual(ctx.exception.code, 2)
        self.assertIn("--extra-manifest works only with --check", err.getvalue())

    def test_bad_input_is_reported_with_exit_2_and_no_traceback(self) -> None:
        # g4.17: YAMLError and KeyError escaped main as tracebacks.
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            root = Path(tmp)
            (root / "claims.yml").write_text("claims: [\n", encoding="utf-8")
            bad_yaml = run_main(tmp)
            write_claims(root, [claim("claim_a", "Intro.")])
            manifest = yaml.safe_load((root / "cache_manifest.yml").read_text())
            del manifest["entries"][0]["fetched_at"]
            (root / "cache_manifest.yml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
            bad_manifest = run_main(tmp)
            written = (root / "evidence_ledger.yml").exists()
        self.assertEqual((bad_yaml[0], bad_manifest[0]), (2, 2))
        self.assertIn("not valid YAML", bad_yaml[2])
        self.assertIn("fetched_at must be a date", bad_manifest[2])
        self.assertNotIn("Traceback", bad_yaml[2] + bad_manifest[2])
        self.assertFalse(written)

    def test_chapters_are_checked_against_this_repository_by_default(self) -> None:
        # g4.22: without --content-root, a chapter id with no file passed.
        with make_folder([dict(claim("claim_a", "Intro."), chapters=["g/no-such-chapter"])]) as tmp:
            code, _, err = run_main(tmp)
        self.assertEqual(code, 2)
        self.assertIn("chapter g/no-such-chapter has no file", err)
        self.assertEqual(bl.CONTENT_ROOT, Path(__file__).resolve().parents[2] / "src/content")

    def test_check_mode_lists_topic_clash_and_build_problems_together(self) -> None:
        # gemini#7: a clash stopped the check before anything else was looked at, and a
        # staging file with another topic passed.
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            root = Path(tmp)
            staged = [
                claim("claim_a", "Intro."),
                claim("claim_b", "x", url="https://example.com/u"),
            ]
            doc = {"schema_version": 1, "topic": "other", "claims": staged}
            (root / "s.yml").write_text(yaml.safe_dump(doc), encoding="utf-8")
            code, _, err = run_main(tmp, "--check", str(root / "s.yml"), "--content-root", tmp)
        self.assertEqual(code, 2)
        for message in (
            "topic 'other' is not claims.yml's 't'",
            "ids already in claims.yml: claim_a",
            "https://example.com/u is not in cache_manifest.yml",
        ):
            self.assertIn(message, err)

    def test_an_empty_ledger_is_not_written(self) -> None:
        # codex#2: a claims file with no claims overwrote both outputs with empty ones.
        with make_folder([]) as tmp:
            code, _, err = run_main(tmp, "--content-root", f"{tmp}/content")
            written = (Path(tmp) / "evidence_ledger.yml").exists()
        self.assertEqual(code, 2)
        self.assertIn("yields no evidence", err)
        self.assertFalse(written)

    def test_a_bad_family_writes_neither_file(self) -> None:
        # codex#6: an unquoted date in family reached json.dumps after the ledger was written.
        with make_folder([dict(claim("claim_a", "Intro."), family=date(2026, 12, 7))]) as tmp:
            code, _, err = run_main(tmp, "--content-root", f"{tmp}/content")
            names = sorted(p.name for p in Path(tmp).iterdir())
        self.assertEqual(code, 2)
        self.assertIn("family must be a string", err)
        self.assertNotIn("evidence_ledger.yml", names)


class ManifestResolutionTests(unittest.TestCase):
    ROW = {"cache_id": "c", "source_url": "https://a", "fetched_at": "2026-12-07", "text_path": "x"}

    def manifest(self, entries: list, root: str = "/c") -> Path:
        """Write a manifest holding *entries* to a temporary file; return its path."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "m.yml"
        path.write_text(yaml.safe_dump({"cache_root": root, "entries": entries}), encoding="utf-8")
        return path

    def test_a_revisit_resolves_to_its_capture_and_must_name_one(self) -> None:
        # codex#7: the newest record, a revisit, was handed on although it holds no text.
        capture = dict(self.ROW, fetched_at="2026-12-01")
        revisit = {
            "cache_id": "r",
            "source_url": "https://a",
            "fetched_at": "2026-12-07",
            "record_type": "revisit",
            "refers_to_cache_id": "c",
        }
        self.assertEqual(bl.load_manifest(self.manifest([capture, revisit]))["https://a"], capture)
        with self.assertRaisesRegex(ValueError, "refers_to_cache_id c9 names no capture"):
            bl.load_manifest(self.manifest([capture, dict(revisit, refers_to_cache_id="c9")]))

    def test_one_cache_id_for_two_files_is_refused(self) -> None:
        # codex#4: the toolkit reads whichever entry with the id comes last.
        alias = dict(self.ROW, source_url="https://alias")  # one body fetched from two URLs
        self.assertEqual(len(bl.load_manifest(self.manifest([self.ROW, alias]))), 2)
        with self.assertRaisesRegex(ValueError, "cache_id c names text_path 'x' in .* but 'y'"):
            bl.load_manifest(self.manifest([self.ROW, dict(alias, text_path="y")]))

    def test_rights_status_must_be_one_the_toolkit_knows(self) -> None:
        with self.assertRaisesRegex(ValueError, "rights_status must be one of"):
            bl.load_manifest(self.manifest([dict(self.ROW, rights_status="secret")]))

    def test_merging_resolves_each_manifest_and_refuses_conflicts(self) -> None:
        # codex#8 / gemini#6: roots were compared as text, and a relative root or text path was
        # read from the temporary folder of the merged file. codex#4: a clashing id passed.
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "s").mkdir()
            (d / "main.yml").write_text(
                yaml.safe_dump({"cache_root": "~/x", "entries": [self.ROW]})
            )
            staged = dict(self.ROW, cache_id="d", source_url="https://b")
            (d / "s" / "st.yml").write_text(
                yaml.safe_dump({"cache_root": "./cache", "entries": [staged]})
            )
            out = bl.merged_manifest([d / "main.yml", d / "s" / "st.yml"], d / "m.yml")
            merged = yaml.safe_load(out.read_text())
            (d / "s" / "clash.yml").write_text(
                yaml.safe_dump({"cache_root": "./cache", "entries": [self.ROW]})
            )
            with self.assertRaisesRegex(ValueError, "cache_id c names text_path"):
                bl.merged_manifest([d / "main.yml", d / "s" / "clash.yml"], d / "m2.yml")
            expected = [
                str((Path("~/x").expanduser() / "x").resolve()),
                str((d / "s" / "cache" / "x").resolve()),
            ]
        self.assertEqual([e["text_path"] for e in merged["entries"]], expected)


class ChapterIdTests(unittest.TestCase):
    def test_chapter_ids_stay_under_the_content_root_and_md_counts(self) -> None:
        # codex#14: "../x" or an absolute id passed when it named a file outside the root.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "content"
            (root / "g").mkdir(parents=True)
            (root / "g" / "01.md").write_text("", encoding="utf-8")
            (Path(tmp) / "outside.mdx").write_text("", encoding="utf-8")
            ids = ["g/01", "../outside", f"{tmp}/outside", "g//01", "./g/01"]
            problems = bl.missing_chapters([{"id": "claim_a", "chapters": ids}], root)
        self.assertEqual(len(problems), 4, problems)
        self.assertTrue(all("is not <guide>/<file stem>" in p for p in problems))


class WriteTogetherTests(unittest.TestCase):
    def test_both_files_are_replaced(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            a.write_text("old a", encoding="utf-8")
            bl.write_together({a: "new a", b: "new b"})
            self.assertEqual((a.read_text(), b.read_text()), ("new a", "new b"))
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["a", "b"])

    def test_a_failed_replacement_rolls_back_the_others(self) -> None:
        # codex#6: the ledger was replaced before the graph was written; a failure left a new
        # ledger beside an old graph.
        with tempfile.TemporaryDirectory() as tmp:
            ledger, graph = Path(tmp) / "evidence_ledger.yml", Path(tmp) / "claim_graph.jsonl"
            ledger.write_text("old ledger", encoding="utf-8")
            graph.mkdir()
            with self.assertRaises(OSError):
                bl.write_together({ledger: "new ledger", graph: "new graph"})
            self.assertEqual(ledger.read_text(), "old ledger")
            self.assertEqual(
                sorted(p.name for p in Path(tmp).iterdir()),
                ["claim_graph.jsonl", "evidence_ledger.yml"],
            )


class AnchorTimeoutTests(unittest.TestCase):
    def test_a_hung_toolkit_is_an_error_not_a_hang(self) -> None:
        # gemini#17: subprocess.run had no timeout.
        with tempfile.TemporaryDirectory() as tmp:
            slow = Path(tmp) / "slow.py"
            slow.write_text("import time\ntime.sleep(30)\n", encoding="utf-8")
            with (
                mock.patch.object(bl, "TOOLKIT", slow),
                mock.patch.object(bl, "ANCHOR_TIMEOUT", 0.5),
            ):
                with self.assertRaisesRegex(ValueError, "timed out after 0.5 s"):
                    bl.anchor(Path(tmp) / "m.yml", "c", "x", None)


if __name__ == "__main__":
    unittest.main()
