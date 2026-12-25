#!/usr/bin/env python3
"""Check the three logs that form the learning memory of the build layer.

The process-coach takes all its figures from these logs, so a malformed line
gives a wrong conclusion. Readers of the logs kept missing the same kind of
mistake: free text pasted behind a fixed value, a missing field, two logs that
disagree. This script finds those in a second.

Checked: encoding, number of fields, dates, fixed values, whole numbers, the
format line in the header, whether each task has its own name, and whether the
number of rounds in the task log fits the findings.

Not checked: whether a finding or a lesson is true, whether a finished task is
missing from the task log, whether the two logs spell a task name differently
(the script reports only a difference in capitals), and anything outside the
three logs. A clean result covers the form, not the content.

    python3 scripts/lint_logs.py                    # checks logs/
    python3 scripts/lint_logs.py example/logs       # checks another folder

Exit code: 0 = clean, 1 = problems found, 2 = nothing was checked.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

SCHEMAS = {
    "findings.md": {
        "fields": ["date", "task", "round", "source", "check",
                   "finding", "severity", "status"],
        "values": {
            "source": {"reviewer", "external", "human"},
            "severity": {"red", "amber"},
            "status": {"open", "fixed", "disputed", "dropped"},
        },
        "numbers": ["round"],
    },
    "task-log.md": {
        "fields": ["date", "task", "kind", "rounds",
                   "human interventions", "expected benefit", "outcome", "note"],
        "values": {
            "kind": {"new", "change", "small"},
            "outcome": {"in use", "delivered", "rolled back", "aborted", "parked"},
        },
        "numbers": ["rounds", "human interventions"],
    },
    "lessons.md": {
        "fields": ["date", "noted by", "kind", "lesson", "status"],
        "values": {
            "noted by": {"requirements-analyst", "artifact-builder",
                         "cold-reviewer", "process-coach", "human"},
            "status": {"open", "proposal", "adopted", "rejected", "confirmed"},
        },
        "numbers": [],
    },
}
FORMAT_LINE = re.compile(r"^Format: `([^`]+)`", re.MULTILINE)
# Left over when UTF-8 text was read with the wrong encoding.
DAMAGED = ("\ufffd", "\u00c3", "\u00e2\u20ac")


def data_lines(text):
    """Yield (line number, fields) for every data line.

    That is every line with a separator, except the format line, and every
    filled line under the last heading. So the script reports a
    broken line instead of skipping it."""
    lines = text.splitlines()
    heading = max((n for n, line in enumerate(lines, 1)
                   if line.startswith("## ")), default=len(lines))
    for number, line in enumerate(lines, 1):
        if line.startswith("Format:"):
            continue
        if "|" in line or (number > heading and line.strip()):
            yield number, [field.strip() for field in line.split("|")]


def is_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def check_file(name, text, schema):
    """Yield (line number, problem) for one log."""
    fields = schema["fields"]
    for number, line in enumerate(text.splitlines(), 1):
        if any(mark in line for mark in DAMAGED):
            yield number, "damaged characters, probably a wrong encoding"
    header = FORMAT_LINE.search(text)
    if not header:
        yield 0, "no format line in the header"
    elif header[1].count("|") + 1 != len(fields):
        yield 0, (f"format line has {header[1].count('|') + 1} fields, "
                  f"expected {len(fields)}")
    for number, values in data_lines(text):
        if len(values) != len(fields):
            yield number, (f"{len(values)} fields, expected {len(fields)} "
                           f"({', '.join(fields)})")
            continue
        row = dict(zip(fields, values))
        if not is_date(row["date"]):
            yield number, f"date {row['date']!r} is not a valid YYYY-MM-DD"
        for field in fields:
            if not row[field]:
                yield number, f"{field} is empty"
        for field, allowed in schema["values"].items():
            if row[field] and row[field] not in allowed:
                yield number, (f"{field} {row[field]!r} is not one of: "
                               f"{', '.join(sorted(allowed))}")
        for field in schema["numbers"]:
            if row[field] and not re.fullmatch(r"[0-9]+", row[field]):
                yield number, f"{field} {row[field]!r} is not a whole number"


def check_tasks(findings, tasks):
    """Compare the task log with the findings, by task name.

    The rounds may not be lower than the last round with a finding. Higher is
    fine: a clean last round leaves no finding. Findings without a task line
    are fine too: that task is still running."""
    last = {}
    for _, row in data_lines(findings):
        if len(row) == 8 and re.fullmatch(r"[0-9]+", row[2]):
            last[row[1]] = max(last.get(row[1], 0), int(row[2]))
    seen = set()
    for number, row in data_lines(tasks):
        if len(row) != 8:
            continue
        name, rounds = row[1], row[3]
        if name.casefold() in seen:
            yield number, f"task {name!r} is already in the log; give each task its own name"
        seen.add(name.casefold())
        for other in last:
            if other != name and other.casefold() == name.casefold():
                yield number, f"findings.md spells task {name!r} as {other!r}"
        if re.fullmatch(r"[0-9]+", rounds) and int(rounds) < last.get(name, 0):
            yield number, (f"rounds is {rounds}, but findings.md goes up "
                           f"to round {last[name]} for this task")


def main():
    # A console that cannot show a character must not stop the report.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "folder", nargs="?", type=Path,
        default=Path(__file__).resolve().parent.parent / "logs",
        help="folder with the three logs (default: logs/ next to scripts/)")
    folder = parser.parse_args().folder

    texts, problems, lines = {}, [], 0
    for name, schema in SCHEMAS.items():
        try:
            texts[name] = (folder / name).read_bytes().decode("utf-8-sig")
        except FileNotFoundError:
            problems.append((name, 0, "file not found"))
            continue
        except (OSError, UnicodeDecodeError) as error:
            problems.append((name, 0, f"cannot be read: {error}"))
            continue
        lines += sum(1 for _ in data_lines(texts[name]))
        problems += [(name, *p) for p in check_file(name, texts[name], schema)]
    if not texts:
        print(f"NOTHING WAS CHECKED: no readable logs in {folder}", file=sys.stderr)
        return 2
    if "findings.md" in texts and "task-log.md" in texts:
        problems += [("task-log.md", *p) for p in
                     check_tasks(texts["findings.md"], texts["task-log.md"])]

    if not problems and not lines:
        print(f"NOTHING WAS CHECKED: the logs in {folder} are still empty", file=sys.stderr)
        return 2
    for name, number, problem in problems:
        print(f"{name}:{number}: {problem}" if number else f"{name}: {problem}")
    result = f"{len(problems)} PROBLEMS" if problems else "Clean"
    print(f"{result}: {lines} lines in {len(texts)} logs in {folder}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
