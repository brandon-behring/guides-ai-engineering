#!/usr/bin/env python3
r"""Blind acceptance check for corrections: a finder, a checker, then a script.

Adapted from claude-books' acceptance rule Q9a. The spec
(``docs/research/existing_guides_refresh/blind_check.yml``) lists, per correction, a neutral topic
question, the old claim, the ledger URLs of its sources and the built pages that now cover the
topic. Two kinds of blind agent take part. Neither sees CORRECTIONS.md, the writers' reports,
``claims.yml`` or this spec.

1. ``find-pack`` gives a *finder* the topic questions and the built pages as text. The finder
   copies, verbatim, the passage each page now gives on each topic (``found.json``).
2. ``check-pack`` confirms that each found passage is on its built page (or in its demo file),
   then gives a *checker* the old claims and the found passages, shuffled and unlabelled, with the
   cached source pages. The checker judges each statement and quotes the source passage behind
   each verdict (``verdicts.json``). The key that says which statement is old stays outside the
   checker's folder.
3. ``verify`` fails on a missing verdict, a source quotation that is not on its source page, an old
   claim the checker did not reject, or a found passage it did not judge ``supported``. A verdict
   of ``partly supported`` passes only if ``--adjudication`` gives the reason, and the report lists
   every such acceptance. For a found passage (``kind: new``, the default) the reason says why the
   part no source states is the chapter's own reasoning. For an old claim (``kind: old``) it says
   which overreach the checker named: a scope correction makes the old claim wider than its
   source, which a careful checker calls partly supported rather than false. A ``supported`` old
   claim can never be accepted.

Usage::

    python3 scripts/research/blind_check.py find-pack  --out DIR
    python3 scripts/research/blind_check.py check-pack --out DIR
    python3 scripts/research/blind_check.py verify     --out DIR [--adjudication FILE]

``--entries B03,B04`` limits any command to those spec entries (a second round).

Exit 0 when every check passes, 1 when one fails, 2 on unreadable input.
"""

from __future__ import annotations

import argparse
import html
import json
import random
import re
import shutil
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from find_excerpt import cached_text  # noqa: E402

FOLDER = Path("docs/research/existing_guides_refresh")
SPEC = FOLDER / "blind_check.yml"
MANIFEST = FOLDER / "cache_manifest.yml"
DIST = Path("dist")
DEMOS = Path("src/data")
SEED = 20261207
VERDICTS = ("supported", "partly supported", "not supported", "contradicted")
REJECT = {"not supported", "contradicted"}
BLOCK_TAGS = (
    "p|div|li|ul|ol|h[1-6]|tr|td|th|table|section|article|aside|header|footer|nav|br|summary"
    "|details|blockquote|pre|figure|figcaption|dt|dd"
)
BLOCK = re.compile(rf"</?({BLOCK_TAGS})\b[^>]*>", re.I)
HIDDEN = re.compile(r"<(script|style|template|noscript|svg)\b.*?</\1>", re.S | re.I)
STYLING = re.compile(r"<(style|svg)\b.*?</\1>", re.S | re.I)
MATHML = re.compile(r'<span class="katex-mathml">.*?</span>', re.S)
UNIFY = str.maketrans(
    {0x201C: '"', 0x201D: '"', 0x2018: "'", 0x2019: "'", 0xA0: " ", 0x2009: " ", 0x202F: " "}
)
FINDER_BRIEF = """# Blind check: topics

Read only the files in this folder. For each topic below, read its page files (and demo files, if
listed) and copy, verbatim, the passage that answers the topic question as the pages now answer it:
one sentence, or two or three consecutive sentences when one does not carry the answer. Copy the
text exactly as it appears in the file.

If a page also gives a different answer somewhere else, copy that passage too, into
`other_answers`.

Write `found.json` in this folder: a JSON list with one object per topic, with the keys `id`,
`page` (the page id, or the demo file name), `quote`, `other_answers` (a list, usually empty) and
`note`.
"""
CHECKER_BRIEF = """# Blind check: statements

Read only the files in this folder. Each statement below names the source files to judge it
against. Some statements are true and some are false; judge each on its own. For each statement:

1. Give a verdict about the present, against those sources only: `supported`, `partly supported`,
   `not supported` (the sources do not say it) or `contradicted` (the sources say otherwise).
2. Quote, verbatim, the one passage of a source file that most decides the verdict, and name the
   file. Copy it exactly as it appears in the file. Do not join passages that are apart in the file.

Write `verdicts.json` in this folder: a JSON list with one object per statement, with the keys
`id`, `verdict`, `source` (for example `S1`), `quote` and `reason`.
"""


def load_spec(path: Path) -> list[dict]:
    r"""Return the spec's entries; raise ValueError on a missing key or a duplicate id.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "s.yml"
    >>> _ = f.write_text("entries:\n- {id: B1, topic: t, old_claim: o, sources: [u], pages: [g/s]}")
    >>> [e["id"] for e in load_spec(f)]
    ['B1']
    """
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    entries = doc.get("entries") or []
    if not entries:
        raise ValueError(f"{path}: no entries")
    seen: set[str] = set()
    for entry in entries:
        missing = {"id", "topic", "old_claim", "sources", "pages"} - set(entry)
        if missing:
            raise ValueError(f"{path}: entry {entry.get('id')!r} lacks {sorted(missing)}")
        if entry["id"] in seen:
            raise ValueError(f"{path}: duplicate id {entry['id']}")
        seen.add(entry["id"])
    return entries


def html_text(raw: str, main_only: bool = True, keep_scripts: bool = False) -> str:
    r"""Return the readable text of an HTML page, one block per line.

    Scripts, styles, SVG and KaTeX's MathML copy are dropped, and line breaks inside a block
    become spaces. With *main_only*, only the ``<main>`` element is kept when there is one. With
    *keep_scripts*, the text inside scripts is kept, for pages that ship their content there.

    Examples
    --------
    >>> html_text("<nav>Menu</nav><main><p>A <b>bold</b>\n  claim.</p><script>x=1</script>"
    ...           "<p>Next</p></main>")
    'A bold claim.\nNext'
    """
    body = MATHML.sub(" ", (STYLING if keep_scripts else HIDDEN).sub(" ", raw))
    main = re.search(r"<main\b.*?</main>", body, re.S | re.I) if main_only else None
    body = BLOCK.sub("\n", re.sub(r"\s+", " ", main.group(0) if main else body))
    body = html.unescape(re.sub(r"<[^>]+>", "", body)).translate(UNIFY)
    lines = (re.sub(r"[ \t]+", " ", line).strip() for line in body.splitlines())
    return "\n".join(line for line in lines if line)


def normalize(text: str) -> str:
    r"""Return *text* for matching: straight quotes, no Markdown emphasis, one space per run.

    Examples
    --------
    >>> normalize(chr(0x201C) + "It" + chr(0x2019) + "s  **here**," + chr(0x201D) + "\n said")
    '"It\'s here," said'
    """
    text = text.translate(UNIFY).replace("\\$", "$")
    text = re.sub(r"[*`]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def built_page(dist: Path, page: str) -> Path:
    """Return the built HTML of ``guide/slug``; raise ValueError if it was not built.

    Examples
    --------
    >>> built_page(Path("/nonexistent"), "g/s")  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    path = dist / "chapters" / page / "index.html"
    if not path.is_file():
        raise ValueError(f"no built page for {page} at {path}; run npm run build")
    return path


def demo_strings(path: Path) -> list[str]:
    """Return every string value in a demo JSON file, depth first.

    Examples
    --------
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "d.json"
    >>> _ = f.write_text('{"a": "x", "b": [{"c": "y"}, 3]}')
    >>> demo_strings(f)
    ['x', 'y']
    """
    out: list[str] = []
    stack: list[object] = [json.loads(path.read_text(encoding="utf-8"))]
    while stack:
        node = stack.pop()
        if isinstance(node, str):
            out.append(node)
        elif isinstance(node, dict):
            stack.extend(reversed(list(node.values())))
        elif isinstance(node, list):
            stack.extend(reversed(node))
    return out


def page_file(page: str) -> str:
    """Return the packet file name of a built page id.

    Examples
    --------
    >>> page_file("evaluation/llm-as-judge")
    'evaluation__llm-as-judge.txt'
    """
    return page.replace("/", "__") + ".txt"


def quote_problem(entry: dict, row: dict | None, dist: Path, demos: Path) -> str | None:
    """Return why a finder's row fails, or None when its quote is on the named page or demo.

    Examples
    --------
    >>> quote_problem({"id": "B1", "pages": ["g/s"]}, None, Path("."), Path("."))
    'B1: the finder returned no passage'
    """
    eid = entry["id"]
    if row is None:
        return f"{eid}: the finder returned no passage"
    quote, where = normalize(str(row.get("quote", ""))), str(row.get("page", ""))
    if not quote:
        return f"{eid}: the finder's passage is empty"
    if where in entry["pages"]:
        text = html_text(built_page(dist, where).read_text(encoding="utf-8"))
        return None if quote in normalize(text) else f"{eid}: the passage is not on {where}"
    if where in (entry.get("demos") or []):
        found = any(quote in normalize(s) for s in demo_strings(demos / where))
        return None if found else f"{eid}: the passage is not in {where}"
    return f"{eid}: {where!r} is not one of the entry's pages or demos"


def load_rows(out: Path, pattern: str) -> dict[str, dict]:
    """Return the rows of every JSON list matching *pattern* under *out*, keyed by ``id``.

    Examples
    --------
    >>> load_rows(Path("/nonexistent"), "*/found.json")
    {}
    """
    rows: dict[str, dict] = {}
    for path in sorted(out.glob(pattern)):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError(f"{path}: expected a JSON list, found {type(data).__name__}")
        for row in data:
            rows[str(row.get("id"))] = row
    return rows


def fresh_folder(folder: Path, subs: tuple[str, ...]) -> Path:
    """Empty *folder* and create its sub-folders; return it.

    Examples
    --------
    >>> import tempfile
    >>> f = fresh_folder(Path(tempfile.mkdtemp()) / "x", ("a",))
    >>> sorted(p.name for p in f.iterdir())
    ['a']
    """
    if folder.exists():
        shutil.rmtree(folder)
    for sub in subs:
        (folder / sub).mkdir(parents=True)
    return folder


def find_pack(entries: list[dict], out: Path, size: int, dist: Path, demos: Path) -> list[Path]:
    """Write the finders' folders under ``out/find``; return them.

    Each holds ``questions.md`` (ids, topic questions and file names only), the built pages as
    text and the demo files. No old claim, source or correction is written.

    Examples
    --------
    >>> find_pack([], Path("/nonexistent"), 0, Path("."), Path("."))  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: batch size must be >= 1, got 0
    """
    if size < 1:
        raise ValueError(f"batch size must be >= 1, got {size}")
    folders = []
    for n, start in enumerate(range(0, len(entries), size), 1):
        batch = entries[start : start + size]
        folder = fresh_folder(out / "find" / f"batch-{n}", ("pages", "demos"))
        lines = [FINDER_BRIEF]
        for entry in batch:
            pages = ", ".join(f"`pages/{page_file(p)}` (page id `{p}`)" for p in entry["pages"])
            lines += [
                f"## {entry['id']}",
                f"- Topic question: {entry['topic']}",
                f"- Pages: {pages}",
            ]
            for page in entry["pages"]:
                raw = built_page(dist, page).read_text(encoding="utf-8")
                (folder / "pages" / page_file(page)).write_text(html_text(raw) + "\n")
            for demo in entry.get("demos") or []:
                shutil.copy(demos / demo, folder / "demos" / demo)
            if entry.get("demos"):
                lines.append("- Demo files: " + ", ".join(f"`demos/{d}`" for d in entry["demos"]))
            lines.append("")
        (folder / "questions.md").write_text("\n".join(lines))
        folders.append(folder)
    return folders


def source_text(url: str, manifests: list[Path]) -> str:
    """Return a cached source as text: HTML is reduced to its visible text, other text is kept.

    A page whose visible text is under 2,000 characters and under 5% of the page ships its content
    in a script (as some documentation sites do), so the script text is kept.

    Examples
    --------
    >>> source_text("https://nowhere.invalid/", [])  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ValueError: ...
    """
    text = cached_text(url, manifests)
    is_html = re.search(r"<(html|body|div|p)\b", text[:20000], re.I)
    if not is_html:
        return text
    visible = html_text(text, main_only=False)
    if len(visible) < 2000 and len(visible) < 0.05 * len(text):
        return html_text(text, main_only=False, keep_scripts=True)
    return visible


def check_pack(
    entries: list[dict], found: dict[str, dict], out: Path, size: int, manifests: list[Path]
) -> list[Path]:
    """Write the checkers' folders under ``out/check`` and their keys under ``out/keys``.

    Entries are sorted by their first source, so a batch shares source pages. Each entry gives two
    statements, its old claim and the finder's passage, shuffled with a fixed seed under neutral
    ids. Only the key, outside the checker's folder, says which is which.

    Examples
    --------
    >>> check_pack([], {}, Path("/nonexistent"), 0, [])  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ValueError: batch size must be >= 1, got 0
    """
    if size < 1:
        raise ValueError(f"batch size must be >= 1, got {size}")
    ordered = sorted(entries, key=lambda e: (e["sources"][0], e["id"]))
    folders = []
    (out / "keys").mkdir(parents=True, exist_ok=True)
    for n, start in enumerate(range(0, len(ordered), size), 1):
        batch = ordered[start : start + size]
        folder = fresh_folder(out / "check" / f"batch-{n}", ("sources",))
        urls = list(dict.fromkeys(u for e in batch for u in e["sources"]))
        sid = {u: f"S{i}" for i, u in enumerate(urls, 1)}
        for url, name in sid.items():
            text = f"URL: {url}\n\n{source_text(url, manifests)}\n"
            (folder / "sources" / f"{name}.txt").write_text(text)
        statements = [
            (e, kind, text)
            for e in batch
            for kind, text in (("old", e["old_claim"]), ("new", found[e["id"]]["quote"]))
        ]
        random.Random(f"{SEED}-{n}").shuffle(statements)
        key, lines = {}, [CHECKER_BRIEF]
        for i, (entry, kind, text) in enumerate(statements, 1):
            tid = f"T{i:02d}"
            key[tid] = {"entry": entry["id"], "kind": kind}
            files = ", ".join(f"`sources/{sid[u]}.txt`" for u in entry["sources"])
            lines += [f"## {tid}", "", f"> {normalize(text)}", "", f"- Sources: {files}", ""]
        (folder / "statements.md").write_text("\n".join(lines))
        (out / "keys" / f"batch-{n}.json").write_text(json.dumps(key, indent=1) + "\n")
        folders.append(folder)
    return folders


def load_adjudication(path: Path | None) -> dict[tuple[str, str], str]:
    r"""Return (entry id, kind) -> reason from an adjudication file.

    An adjudication records why a statement the checker judged ``partly supported`` is accepted.
    ``kind`` is ``new`` (the default: a found passage whose unsourced part is the chapter's own
    reasoning) or ``old`` (an old claim the checker found wider than its source, which is the
    overreach the correction removed). Raise ValueError on a missing id or reason, an unknown
    kind, or the same (id, kind) twice.

    Examples
    --------
    >>> load_adjudication(None)
    {}
    >>> import tempfile
    >>> f = Path(tempfile.mkdtemp()) / "a.yml"
    >>> _ = f.write_text("entries:\n- {id: B1, accepted_because: the advice is the chapter's own}")
    >>> load_adjudication(f)
    {('B1', 'new'): "the advice is the chapter's own"}
    """
    if path is None:
        return {}
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out: dict[tuple[str, str], str] = {}
    for row in doc.get("entries") or []:
        reason = str(row.get("accepted_because") or "").strip()
        if not row.get("id") or not reason:
            raise ValueError(f"{path}: every adjudication needs an id and accepted_because")
        kind = str(row.get("kind") or "new")
        if kind not in ("new", "old"):
            raise ValueError(f"{path}: {row['id']} has kind {kind!r}; use new or old")
        key = (str(row["id"]), kind)
        if key in out:
            raise ValueError(f"{path}: {row['id']} ({kind}) is adjudicated twice")
        out[key] = reason
    return out


def verdict_problem(
    tid: str,
    key: dict,
    row: dict | None,
    folder: Path,
    accepted: dict[tuple[str, str], str] | None = None,
) -> str | None:
    """Return why one checker verdict fails, or None when it passes.

    A statement judged ``partly supported`` passes only when *accepted* names its (entry, kind).
    Nothing else can be accepted: not a supported old claim, an unsupported or contradicted found
    passage, a missing verdict or a quote off its page.

    Examples
    --------
    >>> verdict_problem("T01", {"entry": "B1", "kind": "old"}, None, Path("."))
    'B1 (old, T01): no verdict'
    """
    label = f"{key['entry']} ({key['kind']}, {tid})"
    if row is None:
        return f"{label}: no verdict"
    verdict = str(row.get("verdict", "")).strip().lower()
    if verdict not in VERDICTS:
        return f"{label}: unknown verdict {row.get('verdict')!r}"
    source = folder / "sources" / f"{row.get('source')}.txt"
    quote = normalize(str(row.get("quote", "")))
    if not source.is_file():
        return f"{label}: no source file {row.get('source')!r}"
    if not quote or quote not in normalize(source.read_text(encoding="utf-8")):
        return f"{label}: the quoted passage is not on {source.name}"
    reviewed = verdict == "partly supported" and (key["entry"], key["kind"]) in (accepted or {})
    if key["kind"] == "old" and verdict not in REJECT and not reviewed:
        return f"{label}: the old claim was judged {verdict!r}"
    if key["kind"] == "new" and verdict != "supported" and not reviewed:
        return f"{label}: the page's passage was judged {verdict!r}"
    return None


def verify(
    entries: list[dict],
    out: Path,
    dist: Path,
    demos: Path,
    accepted: dict[tuple[str, str], str] | None = None,
) -> list[str]:
    """Return every problem with the verdicts and passages; an empty list means the check passes.

    Each found passage is looked up on the built page again, since pages change after packing.
    Keys for entries outside *entries* are skipped, so ``--entries`` limits a verify as well.

    Examples
    --------
    >>> verify([{"id": "B1", "pages": []}], Path("/nonexistent"), Path("."), Path("."))
    ['B1: the finder returned no passage', 'B1: no statement was packed']
    """
    found = load_rows(out / "find", "batch-*/found.json")
    problems = [p for e in entries if (p := quote_problem(e, found.get(e["id"]), dist, demos))]
    wanted = {e["id"] for e in entries}
    packed: set[str] = set()
    for key_path in sorted((out / "keys").glob("batch-*.json")):
        folder = out / "check" / key_path.stem
        keys = json.loads(key_path.read_text(encoding="utf-8"))
        rows = load_rows(folder, "verdicts.json")
        for tid, key in keys.items():
            if key["entry"] not in wanted:
                continue
            packed.add(key["entry"])
            problem = verdict_problem(tid, key, rows.get(tid), folder, accepted)
            if problem:
                problems.append(problem)
    problems += [f"{e['id']}: no statement was packed" for e in entries if e["id"] not in packed]
    return problems


def run(args: argparse.Namespace) -> int:
    """Run one command; return its exit code. Errors propagate to ``main``.

    Examples
    --------
    >>> run(argparse.Namespace(command="verify", spec=Path("/nonexistent.yml")))
    Traceback (most recent call last):
    FileNotFoundError: [Errno 2] No such file or directory: '/nonexistent.yml'
    """
    entries = load_spec(args.spec)
    if getattr(args, "entries", None):
        wanted = [e.strip() for e in args.entries.split(",") if e.strip()]
        unknown = sorted(set(wanted) - {e["id"] for e in entries})
        if unknown:
            raise ValueError(f"--entries names ids not in the spec: {unknown}")
        entries = [e for e in entries if e["id"] in wanted]
    if args.command == "find-pack":
        folders = find_pack(entries, args.out, args.batch_size, args.dist, args.demos)
        print(f"blind-check: {len(entries)} topics in {len(folders)} finder batch(es)")
        return 0
    if args.command == "check-pack":
        found = load_rows(args.out / "find", "batch-*/found.json")
        problems = [
            p for e in entries if (p := quote_problem(e, found.get(e["id"]), args.dist, args.demos))
        ]
        for row in found.values():
            for other in row.get("other_answers") or []:
                print(f"blind-check: {row.get('id')} other answer on {row.get('page')}: {other}")
        if problems:
            print("\n".join(problems))
            print(f"blind-check: {len(problems)} finder passage(s) failed; nothing packed")
            return 1
        folders = check_pack(entries, found, args.out, args.batch_size, args.manifest)
        print(f"blind-check: {2 * len(entries)} statements in {len(folders)} checker batch(es)")
        return 0
    accepted = load_adjudication(getattr(args, "adjudication", None))
    problems = verify(entries, args.out, args.dist, args.demos, accepted)
    for problem in problems:
        print(problem)
    failed = {p.split(" ")[0].rstrip(":") for p in problems}
    ids = {e["id"] for e in entries}
    used = sorted(k for k in accepted if k[0] in ids and k[0] not in failed)
    for eid, kind in used:
        print(f"blind-check: {eid} ({kind}) accepted on review: {accepted[(eid, kind)]}")
    print(
        f"blind-check: {len(entries) - len(failed)}/{len(entries)} corrections pass"
        f" ({len({eid for eid, _ in used})} of them with a statement accepted on review)"
    )
    return 1 if problems else 0


def main(argv: list[str] | None = None) -> int:
    """Parse the arguments and run; return 0, 1 or 2.

    Examples
    --------
    >>> main(["verify", "--out", "/nonexistent", "--spec", "/nonexistent.yml"])
    2
    """
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("command", choices=["find-pack", "check-pack", "verify"])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--spec", type=Path, default=SPEC)
    parser.add_argument("--batch-size", type=int, default=9)
    parser.add_argument("--dist", type=Path, default=DIST)
    parser.add_argument("--demos", type=Path, default=DEMOS)
    parser.add_argument("--manifest", type=Path, action="append", default=None)
    parser.add_argument("--entries", help="comma-separated spec ids to run (default: all)")
    parser.add_argument("--adjudication", type=Path, help="reviewed partly-supported passages")
    args = parser.parse_args(argv)
    args.manifest = args.manifest or [MANIFEST]
    try:
        return run(args)
    except (ValueError, OSError, KeyError, yaml.YAMLError, json.JSONDecodeError) as exc:
        print(f"blind-check: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
