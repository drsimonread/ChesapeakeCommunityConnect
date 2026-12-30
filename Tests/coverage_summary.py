"""Write how much of the code the unit tests ran, app by app.

``run-unit-tests.sh`` runs the unit tests under ``coverage.py``, which notes
every line and every branch that the tests ran. This file reads those notes
and adds a table to the summary of the run, one row for each app:

* "statements" are the lines of code that do something;
* "branches" are the places where the code can go one way or another (each
  ``if``, each loop), counted once for each way.

Coverage is reported, not targeted: there is no figure to reach. Use the table
to find code that no test runs, and never write a test only to raise a figure.

You do not run this file yourself.
"""
import json
import os
import sys

import coverage

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(TESTS_DIR, "Results")
DATA_FILE = os.path.join(RESULTS_DIR, ".coverage")
SUMMARY_FILE = os.path.join(RESULTS_DIR, "unit-summary.md")


def percentage(covered, total):
    """Give covered out of total as a percentage, or a dash if there is none."""
    if total == 0:
        return "-"
    return str(round(100 * covered / total)) + "%"


def app_of(file_name):
    """Say which app (the top folder) a file belongs to."""
    parts = file_name.replace("\\", "/").split("/")
    if len(parts) == 1:
        return "(project folder)"
    return parts[0]


def coverage_table():
    """Read coverage.py's notes and build the table's lines."""
    report_file = os.path.join(RESULTS_DIR, "coverage.json")
    notes = coverage.Coverage(data_file=DATA_FILE)
    notes.load()
    notes.json_report(outfile=report_file, ignore_errors=True)
    with open(report_file, encoding="utf-8") as report:
        files = json.load(report)["files"]
    os.remove(report_file)

    headings = ["statements", "statements run", "branches", "branches run"]
    apps = {}
    for file_name, details in files.items():
        summary = details["summary"]
        row = apps.setdefault(app_of(file_name), dict.fromkeys(headings, 0))
        row["statements"] += summary["num_statements"]
        row["statements run"] += summary["covered_lines"]
        row["branches"] += summary.get("num_branches", 0)
        row["branches run"] += summary.get("covered_branches", 0)

    lines = []
    lines.append("| App | Statements | Run by the tests | Branches | Run by the tests |")
    lines.append("|---|---|---|---|---|")
    totals = dict.fromkeys(headings, 0)
    for app in sorted(apps):
        row = apps[app]
        lines.append("| " + app + " | " + str(row["statements"]) + " | "
                     + percentage(row["statements run"], row["statements"]) + " | "
                     + str(row["branches"]) + " | "
                     + percentage(row["branches run"], row["branches"]) + " |")
        for heading in headings:
            totals[heading] += row[heading]
    lines.append("| **All** | **" + str(totals["statements"]) + "** | **"
                 + percentage(totals["statements run"], totals["statements"]) + "** | **"
                 + str(totals["branches"]) + "** | **"
                 + percentage(totals["branches run"], totals["branches"]) + "** |")
    return lines


def main():
    """Print the coverage table and add it to the summary of the run."""
    if not os.path.exists(DATA_FILE):
        print("No coverage was recorded, so there is no coverage table.")
        return 1
    section = [
        "",
        "## Coverage",
        "",
        "How much of each app's code the unit tests ran. Migrations and the tests "
        "themselves are left out. Coverage is reported, not targeted: there is no "
        "figure to reach.",
        "",
    ] + coverage_table()
    text = "\n".join(section) + "\n"
    with open(SUMMARY_FILE, "a", encoding="utf-8") as output:
        output.write(text)
    print(text)
    print("Added to Tests/Results/unit-summary.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
