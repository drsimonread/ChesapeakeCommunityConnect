"""Run the tests and write a summary of the results.

Django's own test runner prints one total for the whole run. This runner
keeps a note of how every test ended, and then writes a table:

* for the acceptance tests, one row for each requirement (REQ-007 and so on);
* for the unit tests, one row for each app.

You do not run this file yourself. ``run-and-summarise.sh`` and
``run-unit-tests.sh`` hand it to Django with ``--testrunner``, and set
SUMMARY_KIND to say which table is wanted.
"""
import datetime
import os
import re
import subprocess
import unittest

from django.test.runner import DiscoverRunner

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(TESTS_DIR, "Results")
SPECIFICATION = os.path.join(
    TESTS_DIR, "..", "Documentation", "Requirements", "srs.md"
)

# The ways a test can end, in the order the columns are written.
OUTCOMES = ["passed", "failed", "error", "not yet built", "built early", "skipped"]


class RecordingResult(unittest.TextTestResult):
    """A test result that also remembers how each test ended."""

    # Shared by every instance, so the runner can read it after the run.
    records = []

    def note(self, test, outcome):
        """Remember that this test ended with this outcome."""
        RecordingResult.records.append((test.id(), outcome))

    def addSuccess(self, test):
        super().addSuccess(test)
        self.note(test, "passed")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.note(test, "failed")

    def addError(self, test, err):
        super().addError(test, err)
        self.note(test, "error")

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.note(test, "skipped")

    def addExpectedFailure(self, test, err):
        # A test marked "not yet built" failed, as it should until the
        # feature exists.
        super().addExpectedFailure(test, err)
        self.note(test, "not yet built")

    def addUnexpectedSuccess(self, test):
        # A test marked "not yet built" passed: the feature has been built,
        # and the mark should come off.
        super().addUnexpectedSuccess(test)
        self.note(test, "built early")


class SummaryRunner(DiscoverRunner):
    """Django's test runner, with a summary written at the end."""

    def get_resultclass(self):
        return RecordingResult

    def run_suite(self, suite, **kwargs):
        result = super().run_suite(suite, **kwargs)
        write_summary(os.environ.get("SUMMARY_KIND", "acceptance"))
        return result


def requirement_titles():
    """Read each requirement's title from the specification's headings."""
    titles = {}
    try:
        with open(SPECIFICATION, encoding="utf-8") as specification:
            for line in specification:
                match = re.match(r"#### (REQ-\d+): (.*)", line)
                if match:
                    titles[match.group(1)] = match.group(2).strip()
    except OSError:
        pass
    return titles


def group_of(test_id, kind):
    """Say which row of the table a test belongs to."""
    # A file that cannot even be imported is reported by unittest under a
    # made-up name; take that off to find where the file was.
    test_id = test_id.replace("unittest.loader._FailedTest.", "")
    if kind == "acceptance":
        match = re.search(r"test_req_(\d+)", test_id)
        if match:
            return "REQ-" + match.group(1)
        return "(no requirement named)"
    return test_id.split(".")[0]


def git_answer(*arguments):
    """Ask git one question, and give an empty answer if it cannot say."""
    try:
        return subprocess.run(
            ["git", "-C", TESTS_DIR] + list(arguments),
            capture_output=True, text=True, check=False,
        ).stdout.strip()
    except OSError:
        return ""


def write_summary(kind):
    """Print the table, and save it in Tests/Results."""
    counts = {}
    for test_id, outcome in RecordingResult.records:
        row = counts.setdefault(group_of(test_id, kind), dict.fromkeys(OUTCOMES, 0))
        row[outcome] += 1

    titles = requirement_titles() if kind == "acceptance" else {}
    first_heading = "Requirement" if kind == "acceptance" else "App"
    lines = []
    lines.append("| " + first_heading + " | Tests | " + " | ".join(
        heading.capitalize() for heading in OUTCOMES) + " |")
    lines.append("|---|---|" + "---|" * len(OUTCOMES))
    totals = dict.fromkeys(OUTCOMES, 0)
    for group in sorted(counts):
        row = counts[group]
        name = group
        if group in titles:
            name = group + " " + titles[group]
        cells = [str(row[outcome]) for outcome in OUTCOMES]
        lines.append("| " + name + " | " + str(sum(row.values())) + " | "
                     + " | ".join(cells) + " |")
        for outcome in OUTCOMES:
            totals[outcome] += row[outcome]
    lines.append("| **All** | **" + str(sum(totals.values())) + "** | "
                 + " | ".join("**" + str(totals[outcome]) + "**"
                              for outcome in OUTCOMES) + " |")

    bad = totals["failed"] + totals["error"] + totals["built early"]
    verdict = "OK" if bad == 0 else "NOT OK"
    title = "Acceptance tests" if kind == "acceptance" else "Unit tests"
    header = ["# " + title + ": summary of the last run", ""]
    if kind == "acceptance":
        # The unit summary is pasted into the notes on the unit tests, which
        # are committed, so it leaves the date, branch and commit to git.
        header.append(
            "Run on " + datetime.date.today().isoformat()
            + ", branch `" + (git_answer("rev-parse", "--abbrev-ref", "HEAD") or "unknown")
            + "`, commit `" + (git_answer("rev-parse", "--short", "HEAD") or "unknown") + "`.")
        header.append("")
    footer = ["", "Result: `" + verdict + "`."]
    if kind == "acceptance":
        footer.append("")
        footer.append('"Not yet built" counts tests for requirements nobody has '
                      'built yet; they are expected, and do not make the result '
                      'NOT OK. "Built early" counts tests still marked "not yet '
                      'built" that now pass: take the mark off.'
                      ' "Skipped" counts criteria that are checked by hand '
                      '(Tests/manual-checks.md) or in a browser (Tests/Browser).')
    text = "\n".join(header + lines + footer) + "\n"

    os.makedirs(RESULTS_DIR, exist_ok=True)
    file_name = kind + "-summary.md"
    with open(os.path.join(RESULTS_DIR, file_name), "w", encoding="utf-8") as output:
        output.write(text)
    print()
    print(text)
    print("Saved in Tests/Results/" + file_name)
