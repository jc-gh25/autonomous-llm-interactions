#!/usr/bin/env python3
"""Verify runs/README.md index rows against the raw run files.

The runs index is a navigation aid, and a navigation aid that disagrees with
the files it points at is worse than no index at all (see the 2026-12-22
index erratum in runs/README.md). This script cross-checks the index against
the raw logs so the two cannot drift silently.

Checks performed:
1. Every file linked from runs/README.md exists on disk.
2. Topic sanity: an index row whose Topic column says "heater" must point at
   a file whose header topic mentions a heater, and vice versa.
3. Rows in the "Other early/ files" table: the file must exist and the listed
   round count must match the file header.
4. Every run log under runs/ is referenced by the index somewhere
   (warning only, since the index is explicitly a selection).

Only the header region (first 4 KiB) of each log is read; the script is
memory-bounded and stdlib-only. Exit code 0 = clean, 1 = problems found.

Usage: python3 tools/check_run_index.py   (from the repo root or anywhere)
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
INDEX = RUNS / "README.md"
HEADER_BYTES = 4096

LINK_RE = re.compile(r"\[`([^`]+)`\]\(([^)]+\.(?:txt|jsonl))\)")
PLAIN_ROW_RE = re.compile(r"^\|\s*`([^`]+\.txt)`\s*\|([^|]*)\|([^|]*)\|\s*$")


def read_header(path: Path) -> dict:
    """Parse the run-header fields from the first 4 KiB of a log."""
    with open(path, "rb") as fh:
        text = fh.read(HEADER_BYTES).decode("utf-8", errors="replace")
    info = {"model_a": None, "model_b": None, "rounds": None, "topic": ""}
    in_topic = False
    topic_lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("Model A:"):
            info["model_a"] = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("Model B:"):
            info["model_b"] = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("Rounds requested:"):
            match = re.search(r"(\d+)", stripped)
            info["rounds"] = int(match.group(1)) if match else None
        elif stripped.startswith("Original topic:"):
            in_topic = True
        elif in_topic:
            if not stripped or stripped.startswith("===="):
                break
            topic_lines.append(stripped)
    info["topic"] = " ".join(topic_lines)
    return info


def main() -> int:
    problems = []
    warnings = []

    if not INDEX.exists():
        print(f"FAIL: index not found at {INDEX}")
        return 1

    index_text = INDEX.read_text(encoding="utf-8")
    linked_txt = set()

    # Files referenced from a nested folder README (e.g. runs/v2.3.2/) count
    # as indexed; the top-level index delegates to them via folder links.
    for nested in sorted(RUNS.glob("*/README.md")):
        nested_text = nested.read_text(encoding="utf-8")
        for _filename, target in LINK_RE.findall(nested_text):
            if target.endswith(".txt"):
                linked_txt.add(str((nested.parent / target).relative_to(RUNS)))

    for lineno, line in enumerate(index_text.splitlines(), 1):
        # Rows with a link to a run file.
        for filename, target in LINK_RE.findall(line):
            path = RUNS / target
            if not path.exists():
                problems.append(
                    f"line {lineno}: linked file missing on disk: {target}"
                )
                continue
            if target.endswith(".txt"):
                linked_txt.add(target)
                if not path.suffix == ".txt":
                    continue
                # Topic sanity only applies to rows that carry a Topic column
                # (the v1.9 / heater tables), i.e. rows with >= 3 cells.
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 4:
                    topic_col = cells[2].lower()
                    header = read_header(path)
                    says_heater = "heater" in topic_col
                    header_heater = "heater" in header["topic"].lower()
                    if says_heater != header_heater:
                        detail = (
                            "index says heater but file header topic does not"
                            if says_heater
                            else "file header topic mentions heater but index "
                            "row does not"
                        )
                        problems.append(
                            f"line {lineno}: {target}: {detail} "
                            f"(header topic: {header['topic'][:80]!r})"
                        )

        # Rows in the "Other early/ files" table (plain filenames, no link).
        m = PLAIN_ROW_RE.match(line.strip())
        if m:
            filename, _topic, rounds_cell = m.group(1), m.group(2), m.group(3)
            path = RUNS / "early" / filename
            if not path.exists():
                problems.append(f"line {lineno}: listed file missing: early/{filename}")
                continue
            linked_txt.add(f"early/{filename}")
            rounds_match = re.search(r"\d+", rounds_cell)
            if rounds_match:
                header = read_header(path)
                if header["rounds"] != int(rounds_match.group(0)):
                    problems.append(
                        f"line {lineno}: early/{filename}: index says "
                        f"{rounds_match.group(0)} rounds, header says "
                        f"{header['rounds']}"
                    )

    # Every run log should be referenced somewhere in the index.
    for path in sorted(RUNS.rglob("*.txt")):
        rel = str(path.relative_to(RUNS))
        if rel not in linked_txt:
            warnings.append(f"run log not referenced in index: {rel}")

    for item in problems:
        print(f"PROBLEM: {item}")
    for item in warnings:
        print(f"note: {item}")
    if problems:
        print(f"\n{len(problems)} problem(s) found.")
        return 1
    print(f"\nOK: index consistent with run files ({len(linked_txt)} files checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())