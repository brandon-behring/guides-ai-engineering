#!/usr/bin/env python3
"""Merge the Wave 2 review reports into one findings file per writer block.

Usage: python3 merge_findings.py REVIEW_DIR OUT_DIR

A finding is a bullet that starts ``- [must-fix]``, ``- [should-fix]`` or ``- [nit]``, with its
continuation lines. It goes to every block whose files it names: a chapter (``NN-slug.mdx``), its
quiz (``loops_<slug>_demo.json``), or ``mock-loop-scripts.md`` (block E). A finding that names no
block's file goes to ``integrator.md`` (worksheets, ledger, canon). A finding that names files of
several blocks is copied to each, marked "shared with" so each fixer edits only its own files.

Examples
--------
>>> blocks_for("- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:12 — x")
['B']
>>> blocks_for("- [nit] loops_mock_loop_capstone_demo.json; 10-fde-x.mdx")
['D', 'E']
>>> blocks_for("- [nit] companion/interview-loops/round-rules-checklist.md:22 — x")
[]
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

REPORTS = ["facts", "currency", "pedagogy", "demos"]
SEVERITIES = ["must-fix", "should-fix", "nit"]
BLOCK_OF_CHAPTER = {
    "00": "A", "01": "A", "02": "A",
    "03": "B", "04": "B", "05": "B",
    "06": "D", "10": "D", "11": "D",
    "07": "C", "08": "C", "09": "C",
    "12": "E",
}  # fmt: skip
SLUG_OF_CHAPTER = {
    "00": "why-the-loop-changed", "01": "loop-map-by-role", "02": "rules-of-the-round",
    "03": "agentic-coding-round", "04": "the-ai-free-round", "05": "take-home-and-defense",
    "06": "ai-conducted-interviews", "07": "llm-system-design-round", "08": "eval-design-round",
    "09": "debug-the-llm-app-round", "10": "fde-decomposition-and-customer-sim",
    "11": "deep-dive-and-behavioral", "12": "mock-loop-capstone",
}  # fmt: skip
BULLET = re.compile(r"^- \[(must-fix|should-fix|nit)\]")
CHAPTER = re.compile(r"\b(\d\d)-[a-z-]+\.mdx|\b(\d\d):\d")
QUIZ = re.compile(r"loops_([a-z_]+?)(?:_demo)?(?:\.json)?\b")


def blocks_for(text: str) -> list[str]:
    """Return the sorted writer blocks whose files a finding names.

    Parameters
    ----------
    text : str
        The finding, bullet line and continuation lines.

    Returns
    -------
    list of str
        Block letters ``A``–``E``; empty when the finding names none (integrator work).
    """
    found: set[str] = set()
    for m in CHAPTER.finditer(text):
        num = m.group(1) or m.group(2)
        if num in BLOCK_OF_CHAPTER:
            found.add(BLOCK_OF_CHAPTER[num])
    slug_block = {s.replace("-", "_"): BLOCK_OF_CHAPTER[n] for n, s in SLUG_OF_CHAPTER.items()}
    for m in QUIZ.finditer(text):
        if m.group(1) in slug_block:
            found.add(slug_block[m.group(1)])
    if "mock-loop-scripts.md" in text:
        found.add("E")
    return sorted(found)


def findings(path: Path) -> list[tuple[str, str]]:
    """Return (severity, text) for each finding bullet in one report.

    Raises
    ------
    FileNotFoundError
        If the report does not exist.
    """
    out: list[tuple[str, str]] = []
    current: list[str] | None = None
    sev = ""
    for line in path.read_text().splitlines():
        m = BULLET.match(line)
        if m:
            if current is not None:
                out.append((sev, "\n".join(current)))
            sev, current = m.group(1), [line]
        elif current is not None and (line.startswith("  ") or line == ""):
            current.append(line)
        elif current is not None:
            out.append((sev, "\n".join(current).rstrip()))
            current = None
    if current is not None:
        out.append((sev, "\n".join(current).rstrip()))
    return [(s, t.rstrip()) for s, t in out]


def main(argv: list[str]) -> int:
    """Write OUT_DIR/<block>.md and OUT_DIR/integrator.md; print the counts."""
    if len(argv) != 3:
        print("usage: python3 merge_findings.py REVIEW_DIR OUT_DIR", file=sys.stderr)
        return 2
    review_dir, out_dir = Path(argv[1]), Path(argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    per: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    total = 0
    for report in REPORTS:
        path = review_dir / f"{report}.md"
        for sev, text in findings(path):
            total += 1
            blocks = blocks_for(text) or ["integrator"]
            for b in blocks:
                note = ""
                if len(blocks) > 1:
                    others = ", ".join(x for x in blocks if x != b)
                    note = f"\n  - _Shared with block {others}: edit only your own files._"
                per[b][sev].append(f"{text}\n  - _Reviewer: {report}._{note}")
    for b, by_sev in sorted(per.items()):
        name = "integrator" if b == "integrator" else f"block-{b}"
        counts = " · ".join(f"{s} {len(by_sev[s])}" for s in SEVERITIES)
        lines = [f"# Wave 2 review findings: {name}", "", f"Counts: **{counts}**", ""]
        for s in SEVERITIES:
            if by_sev[s]:
                lines += [f"## {s}", ""] + [f + "\n" for f in by_sev[s]]
        (out_dir / f"{name}.md").write_text("\n".join(lines))
        print(f"{name}: {counts}")
    print(f"{total} findings read from {len(REPORTS)} reports")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
