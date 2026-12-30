# QA Lead's Bi-Weekly Report

**Team:** [project]
**QA lead:** [your name]
**Iteration:** [number], [first day] to [last day]

Hand this in through Blackboard on the Monday the iteration ends, and email a copy to your team's leads. Write it outside your team's repository and never commit it: the repository is public.

## Test results on `development`

| Run | Result |
|---|---|
| `bash Tests/run-tests.sh` | [the last line it prints] |
| `bash Tests/run-browser-tests.sh` | [the last line it prints, or "not run" and why] |
| `bash Tests/run-unit-tests.sh` | [its "Result" line, and the totals from the "All" row of its table] |

## Coverage of the unit tests

[Paste the coverage table that `bash Tests/run-unit-tests.sh` prints under its summary. It is also at the end of `Tests/Results/unit-summary.md`.]

[One or two sentences on what the table shows: what has changed since the last iteration, and any app whose code the tests barely run. Coverage is reported, not targeted, so say what it shows and never ask for a test written only to raise a figure.]

## Tests written this iteration

| Requirement | Test file | For |
|---|---|---|
| REQ-[number] [title] | `Tests/[directory]/[file]` | [a requirement now Agreed, or a known fault (issue #)] |

## Requirements verified

[Each requirement whose acceptance tests now pass on `development`, and the date. Write "None" if none.]

## What testing found

| Found | Issue raised | Approved? |
|---|---|---|
| [the fault or gap, in one line] | #[number] | [yes, no or waiting] |

## Manual checks done

[The check's number from `Tests/manual-checks.md`, who did it, and the result. Write "None" if none.]

## Criteria that cannot be tested

[Any acceptance criterion sent back to the requirements lead because no test could be written for it, and why.]

## Who is doing what in QA

| Person | Working on |
|---|---|
| [name] | [tests, manual checks or browser tests, with the issue number] |

[Include any developer who joined QA during the iteration.]

## What I need

[From the project lead, the requirements lead or the instructor. Write "Nothing" if nothing.]
