# QA Lead's Bi-Weekly Report

**Team:** [project]
**QA lead:** [your name]
**Iteration:** [number], [first day] to [last day]

Hand this in through Blackboard on the Monday the iteration ends, and email a copy to your team's leads. Write it outside your team's repository and never commit it: the repository is public.

## Requirements prepared for the next iteration

| Requirement | Where it stands | Notes |
|---|---|---|
| REQ-[number] [title] | [Draft, Agreed or Ready] | [what the client said, what is still open, or the issues raised to build it] |

[Anything the client asked for that is not yet written as a requirement, and any requirement you changed or split during the iteration, and why. Write "Nothing" if nothing.]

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

[Any acceptance criterion you could write no test for, why, and what you have proposed to the client in its place.]

## Who is doing what in QA

| Person | Working on |
|---|---|
| [name] | [tests, manual checks or browser tests, with the issue number] |

[Include any developer who joined QA during the iteration.]

## What I need

[From the project lead, the client or the instructor. Write "Nothing" if nothing.]
