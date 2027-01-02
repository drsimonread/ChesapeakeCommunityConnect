# QA Lead's Bi-Weekly Report

**Team:** Shelfmark (the town library's lending site)
**QA lead:** Margaret
**Iteration:** 2, 2027-02-01 to 2027-02-15

Hand this in through Blackboard on the Monday the iteration ends, and email a copy to your team's leads. Write it outside your team's repository and never commit it: the repository is public.

## Requirements prepared for the next iteration

| Requirement | Where it stands | Notes |
|---|---|---|
| REQ-009 Reserve a book that is on loan | Ready | Agreed on Monday, Feb. 1. Its tests are written, and #54 and #55 are raised to build it |
| REQ-015 Every page works with the keyboard alone | Ready, with one criterion open | Goes back to Ready as five issues, one for each page. Criterion 4 cannot be tested as written (see "Criteria that cannot be tested") |
| REQ-019 A reserved book cannot be renewed | Draft | Split from REQ-007, where it was criterion 3, because it waits for REQ-009. The client has not yet seen the new wording |
| REQ-020 Tell a member when a reserved book comes back | Draft | Asked for by the client at the last review. Not yet checked with them |

The client also asked whether members could pay fines on the site. It is not written as a requirement yet: I need to know whether the library takes payments online at all.

## Test results on `development`

| Run | Result |
|---|---|
| `bash Tests/run-tests.sh` | `Ran 68 tests ... OK (skipped=9, expected failures=13)` |
| `bash Tests/run-browser-tests.sh` | `Ran 11 tests ... OK (expected failures=2)` |
| `bash Tests/run-unit-tests.sh` | `Result: OK`. 44 tests, all passed |

## Coverage of the unit tests

| App | Statements | Run by the tests | Branches | Run by the tests |
|---|---|---|---|---|
| accounts | 212 | 88% | 54 | 70% |
| catalogue | 340 | 91% | 96 | 78% |
| loans | 298 | 74% | 88 | 52% |
| shelfmark | 61 | 84% | 8 | 75% |
| **All** | **911** | **84%** | **246** | **67%** |

Statements run are up from 81 percent last iteration, mostly because of the tests that came with the due-date fix (#38). The loans app is the thinnest: the tests run only about half of its branches, and the renewal rules (REQ-007) are where most of the rest are. I have raised #53 for unit tests of a refused renewal, because that code matters, not to raise the figure.

## Tests written this iteration

| Requirement | Test file | For |
|---|---|---|
| REQ-009 Reserve a book that is on loan | `Tests/Loans/test_req_009_reserve_a_book.py` | Agreed on Monday, Feb. 1; four tests, all marked "not yet built" |
| REQ-004 A member sees only their own loans | `Tests/Accounts/test_req_004_own_loans_only.py` | A known fault (#36): one member could open another's loans page by changing the address |

## Requirements verified

REQ-012 (search the catalogue by title), on 2027-02-11: all three of its acceptance tests pass now that #44 and #45 are merged.

## What testing found

| Found | Issue raised | Approved? |
|---|---|---|
| A search for a title with an apostrophe ("The Handmaid's Tale") finds nothing | #51 | yes |
| The loans page has no heading a screen reader can find | #52 | yes |

## Manual checks done

M-012-1 (search speed with a full catalogue), done by Tim: passed, 1.2 seconds.

## Criteria that cannot be tested

REQ-015, criterion 4: "the site is pleasant to use with a keyboard". "Pleasant" cannot be checked. Proposed to the client in its place: "every control can be reached and used in a sensible order".

## Who is doing what in QA

| Person | Working on |
|---|---|
| Margaret | Tests for REQ-009; verifying REQ-012; this report |
| Tim | Browser tests for the loans page (#50); manual check M-012-1 |
| Edsger (a developer, who joined QA from Monday to Wednesday of the first week with nothing Ready for him to build) | Found and wrote up #51 and #52 |

## What I need

From the client: a decision on REQ-015, criterion 4, before Iteration 3 is planned.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
