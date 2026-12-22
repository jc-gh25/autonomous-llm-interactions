#!/usr/bin/env python3
"""Verify runs/README.md index rows against the raw run files.

The runs index is a navigation aid, and a navigation aid that disagrees with
the files it points at is worse than no index at all (see the 2026-12-22
index erratum in runs/README.md). This script cross-checks the index against
the raw logs so the two cannot drift silently.

Checks performed:
1. Every file linked from runs/README.md exists on disk.
2. Topic sanity (concept-based): every topic concept claimed in an index row's
   Topic column must also be present in that file's header topic. Concepts
   are small keyword groups (heater, new job, town, team/onboarding,
   housemates, building something, working together); the check is
   deliberately one-directional because index cells are summaries, while a
   claimed-but-absent concept is the drift class that actually occurred.
3. Round-count claims ("N rounds", "N-round") in a main-table row's Topic or
   notes cells must match the file header's "Rounds requested".
4. Rows in the "Other early/ files" table: the file must exist, the listed
   round count must match the header, and the quoted topic must carry the
   same concepts as the header topic.
5. Format guards: if the "Other early/ files" section exists but no rows
   parse, or the index contains run-file links but none parse, the table
   format has changed and the checks above have silently stopped running.
6. Every run log under runs/ is referenced by the index somewhere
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
ROUND_CLAIM_RE = re.compile(r"(\d+)\s*-?\s*rounds?\b", re.IGNORECASE)
PLAIN_SECTION_HEADING = "### Other `early/` files"

# Concept name -> header/index keywords; any keyword present means the concept
# is present. Keep groups small and grounded in topics actually used in runs.
TOPIC_CONCEPTS = {
    "heater": ("heater",),
    "new job": ("new job", "first day"),
    "new town": ("town",),
    "team/onboarding": ("colleague", "team", "incoming", "joining"),
    "housemates": ("housemate",),
    "building something": ("build",),
    "working together": ("work together",),
}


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


def concepts_in(text: str) -> set:
    lowered = text.lower()
    return {
        name for name, keywords in TOPIC_CONCEPTS.items()
        if any(keyword in lowered for keyword in keywords)
    }


def check_concepts(lineno: int, target: str, cells_text: str, header: dict,
                   problems: list) -> None:
    """Flag any concept claimed in the index but absent from the header topic."""
    claimed = concepts_in(cells_text)
    present = concepts_in(header["topic"])
    missing = sorted(claimed - present)
    if missing:
        problems.append(
            f"line {lineno}: {target}: index claims topic concept(s) "
            f"{', '.join(missing)} not present in header topic "
            f"({header['topic'][:80]!r})"
        )


def main() -> int:
    problems = []
    warnings = []

    if not INDEX.exists():
        print(f"FAIL: index not found at {INDEX}")
        return 1

    index_text = INDEX.read_text(encoding="utf-8")
    linked_txt = set()
    plain_rows_checked = 0
    link_matches_total = 0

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
            link_matches_total += 1
            path = RUNS / target
            if not path.exists():
                problems.append(
                    f"line {lineno}: linked file missing on disk: {target}"
                )
                continue
            if target.endswith(".txt"):
                linked_txt.add(target)
                # Topic/round checks only apply to rows that carry a Topic
                # column (main tables), i.e. rows with >= 4 cells.
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 4:
                    header = read_header(path)
                    check_concepts(lineno, target, cells[2], header, problems)
                    for claim_cell in (cells[2], cells[3]):
                        for claim in ROUND_CLAIM_RE.findall(claim_cell):
                            if header["rounds"] != int(claim):
                                problems.append(
                                    f"line {lineno}: {target}: index claims "
                                    f"{claim} rounds, header says "
                                    f"{header['rounds']}"
                                )

        # Rows in the "Other early/ files" table (plain filenames, no link).
        m = PLAIN_ROW_RE.match(line.strip())
        if m:
            plain_rows_checked += 1
            filename, topic_cell, rounds_cell = m.group(1), m.group(2), m.group(3)
            path = RUNS / "early" / filename
            if not path.exists():
                problems.append(f"line {lineno}: listed file missing: early/{filename}")
                continue
            linked_txt.add(f"early/{filename}")
            header = read_header(path)
            rounds_match = re.search(r"\d+", rounds_cell)
            if rounds_match and header["rounds"] != int(rounds_match.group(0)):
                problems.append(
                    f"line {lineno}: early/{filename}: index says "
                    f"{rounds_match.group(0)} rounds, header says "
                    f"{header['rounds']}"
                )
            check_concepts(lineno, f"early/{filename}", topic_cell, header,
                           problems)

    # Format guards: silent check-disabling is the failure mode to fence.
    if PLAIN_SECTION_HEADING in index_text and plain_rows_checked == 0:
        problems.append(
            "the 'Other early/ files' section exists but no table rows "
            "parsed — the table format may have changed and its checks "
            "have stopped running"
        )
    if ".txt](" in index_text and link_matches_total == 0:
        problems.append(
            "index contains run-file links but none parsed — the link "
            "format may have changed and its checks have stopped running"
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