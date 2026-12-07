"""Tests for build_ledger.py against a throwaway cache. Needs ~/Claude/research_toolkit.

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
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_ledger as bl  # noqa: E402

PAGE = "<p>Intro.</p> <p>The <code>temperature</code> parameter is removed.</p> <p>Twice: X. X.</p>"


def load_tests(
    _loader: unittest.TestLoader, tests: unittest.TestSuite, _pattern: str
) -> unittest.TestSuite:
    """Run the module's docstring examples as tests too."""
    tests.addTests(doctest.DocTestSuite(bl, optionflags=doctest.ELLIPSIS))
    return tests


def make_folder(claims: list[dict], page: str = PAGE) -> tempfile.TemporaryDirectory:
    """Create a ledger folder with one cached page at https://example.com/a and *claims*."""
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    digest = hashlib.sha256(page.encode()).hexdigest()
    (root / "cache/text/sha256").mkdir(parents=True)
    (root / f"cache/text/sha256/{digest}.txt").write_text(page, encoding="utf-8")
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
    doc = {"schema_version": 1, "topic": "t", "claims": claims}
    (root / "claims.yml").write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    return tmp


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


@unittest.skipUnless(bl.TOOLKIT.is_file(), f"research_toolkit not found at {bl.TOOLKIT}")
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

    def test_same_excerpt_for_two_claims_is_one_entry_with_two_links(self) -> None:
        excerpt = "The <code>temperature</code> parameter is removed."
        with make_folder([claim("claim_a", excerpt), claim("claim_b", excerpt)]) as tmp:
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        self.assertEqual(len(ledger["entries"]), 1)
        self.assertEqual(
            [s["claim_id"] for s in ledger["entries"][0]["supports"]], ["claim_a", "claim_b"]
        )

    def test_repeated_text_needs_an_occurrence(self) -> None:
        with make_folder([claim("claim_a", "X.")]) as tmp:
            with self.assertRaisesRegex(ValueError, "matches 2 spans"):
                bl.build(Path(tmp), "2026-12-07")
        with make_folder([claim("claim_a", "X.", occurrence=2)]) as tmp:
            ledger, _ = bl.build(Path(tmp), "2026-12-07")
        self.assertEqual(len(ledger["entries"]), 1)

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

    def test_main_writes_ledger_and_claim_graph(self) -> None:
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = bl.main([tmp, "--date", "2026-12-07"])
            ledger = yaml.safe_load((Path(tmp) / "evidence_ledger.yml").read_text())
            graph = [
                json.loads(x) for x in (Path(tmp) / "claim_graph.jsonl").read_text().splitlines()
            ]
        self.assertEqual(code, 0)
        self.assertEqual(ledger["schema_version"], 3)
        self.assertEqual(ledger["entries"][0]["evidence_id"], "ev_t_0001")
        self.assertEqual(graph[0]["id"], "claim_a")

    def test_unknown_chapter_is_a_problem_when_content_root_given(self) -> None:
        with make_folder([claim("claim_a", "Intro.")]) as tmp:
            content = Path(tmp) / "content"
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
            good = {
                "schema_version": 1,
                "topic": "t",
                "claims": [
                    claim("claim_b", "Staged page text.", url="https://example.com/b"),
                    claim("claim_c", "Intro."),
                ],
            }
            (root / "good.yml").write_text(yaml.safe_dump(good), encoding="utf-8")
            bad = {"schema_version": 1, "topic": "t", "claims": [claim("claim_a", "Intro.")]}
            (root / "bad.yml").write_text(yaml.safe_dump(bad), encoding="utf-8")
            before = sorted(p.name for p in root.iterdir())
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                ok = bl.main(
                    [
                        tmp,
                        "--check",
                        str(root / "good.yml"),
                        "--extra-manifest",
                        str(root / "staging.yml"),
                    ]
                )
                no_extra = bl.main([tmp, "--check", str(root / "good.yml")])
                clash = bl.main([tmp, "--check", str(root / "bad.yml")])
            after = sorted(p.name for p in root.iterdir())
        self.assertEqual((ok, no_extra, clash), (0, 2, 2))
        self.assertIn("2 claims, 2 evidence entries", out.getvalue())
        self.assertIn("not in cache_manifest.yml", err.getvalue())
        self.assertIn("ids already in claims.yml: claim_a", err.getvalue())
        self.assertEqual(before, after)


class ClaimsFileTests(unittest.TestCase):
    def check(self, claims: list[dict], message: str) -> None:
        with make_folder(claims) as tmp:
            with self.assertRaisesRegex(ValueError, message):
                bl.load_claims(Path(tmp) / "claims.yml")

    def test_shape_errors(self) -> None:
        self.check([claim("bad_id", "Intro.")], "starting with claim_")
        self.check([claim("claim_a", "Intro."), claim("claim_a", "Intro.")], "duplicate id")
        self.check([claim("claim_a", "Intro.", source_type="tweet")], "source_type")
        self.check([claim("claim_a", "Intro.", source_quality="vibes")], "source_quality")
        self.check([claim("claim_a", "")], "excerpt is empty")
        self.check([{"id": "claim_a", "text": "t", "evidence": []}], "no evidence")


if __name__ == "__main__":
    unittest.main()
