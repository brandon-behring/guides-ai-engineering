#!/usr/bin/env python3
"""Merge the six review reports into one findings list per guide, plus a shared list.

Usage: python3 merge_findings.py REVIEW_DIR OUT_DIR REPO

A finding is a bullet that starts ``- [must-fix]``, ``- [should-fix]`` or ``- [nit]``, with its
continuation lines. It goes to the guide whose chapter path it names first; a finding naming an
authored demo JSON goes to the guide whose chapter imports that file; anything else (scripts,
components, companion, ledger, CORRECTIONS.md, computed demos) goes to ``shared.md``.
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

REPORTS = ["math", "demos", "facts", "currency", "pedagogy", "render"]
GUIDES = ["evaluation", "llm-app-engineering", "production-ai-systems", "working-with-ai"]
BULLET = re.compile(r"^- \[(must-fix|should-fix|nit)\]")
CHAPTER = re.compile(r"(?:src/content/)?(evaluation|llm-app-engineering|production-ai-systems|working-with-ai)/\d\d-[\w-]+\.mdx")
DEMO = re.compile(r"(?:src/data/)?(\w+_demo\.json)")


def findings(path: Path) -> list[tuple[str, str]]:
    """Return (severity, text) for each finding bullet in one report."""
    out: list[tuple[str, str]] = []
    current: list[str] | None = None
    sev = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        m = BULLET.match(line)
        if m:
            if current:
                out.append((sev, "\n".join(current)))
            current, sev = [line], m.group(1)
        elif current is not None and (line.startswith("  ") or line.startswith("\t")):
            current.append(line)
        elif current is not None:
            out.append((sev, "\n".join(current)))
            current = None
    if current:
        out.append((sev, "\n".join(current)))
    return out


def demo_owner(repo: Path) -> dict[str, str]:
    """Return demo file name -> guide of the first chapter that imports it."""
    owner: dict[str, str] = {}
    for guide in GUIDES:
        for mdx in sorted((repo / "src/content" / guide).glob("*.mdx")):
            for demo in DEMO.findall(mdx.read_text(encoding="utf-8")):
                owner.setdefault(demo, guide)
    return owner


def computed_demos(repo: Path) -> set[str]:
    """Return the demo files written by scripts/build_demo_data.py."""
    text = (repo / "scripts/build_demo_data.py").read_text(encoding="utf-8")
    return set(re.findall(r"(\w+_demo)\.json", text)) | {
        f"{n}.json" for n in re.findall(r"\"(\w+_demo)\"", text)
    }


def main(review: Path, out: Path, repo: Path) -> int:
    owner, computed = demo_owner(repo), computed_demos(repo)
    groups: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for name in REPORTS:
        path = review / f"{name}.md"
        if not path.is_file():
            print(f"missing report: {path}", file=sys.stderr)
            return 2
        for sev, text in findings(path):
            head = text.split(" — ")[0]
            chapter, demo = CHAPTER.search(head), DEMO.search(head)
            if chapter:
                key = chapter.group(1)
            elif demo and demo.group(1) not in computed and demo.group(1) in owner:
                key = owner[demo.group(1)]
            else:
                key = "shared"
            groups[key].append((sev, name, text))
    out.mkdir(parents=True, exist_ok=True)
    order = {"must-fix": 0, "should-fix": 1, "nit": 2}
    for key, rows in sorted(groups.items()):
        rows.sort(key=lambda r: order[r[0]])
        lines = [f"# Review findings: {key}", ""]
        for sev, name, text in rows:
            lines.append(text.replace(f"- [{sev}]", f"- [{sev}] ({name})", 1))
        (out / f"{key}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        counts = {s: sum(1 for r in rows if r[0] == s) for s in order}
        print(f"{key}: {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])))
