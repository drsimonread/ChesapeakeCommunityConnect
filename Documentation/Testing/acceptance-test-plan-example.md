# Acceptance Test Plan: Shelfmark

**Plan identifier:** ATP-Shelfmark-2027
**Prepared by:** Margaret (QA lead), with Tim
**For release:** 0.1.0

## 1. Introduction

This plan says how we check that Shelfmark, the town library's lending site, does what its specification says before release 0.1.0 is offered to the library. It is written for the librarian (our client), who needs to know what "tested" means when we say it; for the team; and for the instructor.

## 2. References

| Document | Where |
|---|---|
| Software requirements specification | `Documentation/Requirements/srs.md` |
| The acceptance tests | `Tests/` |
| How to run them | `Tests/readme.md` |
| The manual checks | `Tests/manual-checks.md` |
| The unit tests and their notes | `shelfmark/loans/tests/`, `shelfmark/catalogue/tests/`, and `Documentation/unit-tests.md` |

## 3. Test items

The Shelfmark web application on the `development` branch, as it will be tagged `v0.1.0`, running on a team VM with a copy of the library's catalogue of 10,000 books.

## 4. Features to be tested

The eleven requirements whose cards are at Built or beyond: REQ-001 to REQ-004 (accounts), REQ-006 to REQ-009 (loans and reservations), REQ-012 and REQ-018 (search), and REQ-015 for the loans and search pages only.

## 5. Features not to be tested

- REQ-010, REQ-011, REQ-013, REQ-014, REQ-016 and REQ-017: still at Draft or Agreed. Their tests exist where the requirement is Agreed, marked "not yet built".
- REQ-019 (a reserved book cannot be renewed): Ready, not built. Listed as a known problem in the release notes.
- Sending real email: the tests check that a message is made and addressed correctly, not that it arrives.

## 6. Approach

- **Automatic acceptance tests:** Django's test runner, one file for each requirement (`test_req_007_renew_a_loan.py`) and one test for each criterion. They are run at every class and before each review.
- **Browser tests:** Selenium, driving Chrome, for what only a real browser shows: keyboard focus, the layout on a phone-sized screen, and scripts that fail silently.
- **Manual checks:** eight checks that need a person's judgement (for example, that the reason given for a refused renewal is clear). They are done before each release, by somebody who did not build the feature.
- **Accessibility:** axe-core run on every page by a browser test, and a check by hand of each page with the keyboard alone and with a screen reader.

## 7. Pass and fail criteria

- **A test case passes** when its automatic test passes, or the expected result of its manual check is seen and recorded.
- **A requirement passes** when every one of its test cases passes.
- **The release passes** when all eleven requirements in section 4 pass, no test that passed for the last release now fails, and `bash Tests/run-and-summarise.sh` ends in `OK`.

These criteria guide the decision to release; they do not forbid one. The project lead may release a version that does not yet meet every requirement, provided it is secure and runs, and the release notes then list what is missing.

## 8. Suspension and resumption

Testing stops if `development` does not start or its migrations fail. It starts again, from the beginning of the suite, once the project lead confirms that `development` runs.

## 9. Test deliverables

- This plan.
- The tests, in `Tests/`.
- `Tests/Results/acceptance-summary.md`, written by `bash Tests/run-and-summarise.sh`.
- The record of manual checks, in `Tests/manual-checks.md`.

## 10. Testing tasks and schedule

| Task | Who | When |
|---|---|---|
| Write acceptance tests for each Agreed requirement | Margaret, Tim | Before its card moves to Ready |
| Run the whole suite and read the summary | Margaret | Every class, and the day before each review |
| Do the manual checks | Tim, and one developer who did not build the feature | The week before the release |
| Update this plan | Margaret | When a requirement is added, changed or withdrawn |

## 11. Environment

A team VM with Python and PostgreSQL as the set-up guides describe; Chrome and its driver for the browser tests; the test catalogue loaded with `python manage.py loaddata catalogue-10000`; three test members made by the tests themselves (no real member's account is used).

## 12. Responsibilities

| Role | Responsible for |
|---|---|
| QA lead | This plan, the acceptance tests, the summary of each run |
| Developers | The unit tests and `Documentation/unit-tests.md`; fixing what the acceptance tests find |
| Project lead | Deciding when to release, with section 7 as the guide, and telling the QA lead when it is done |
| Client | Accepting or rejecting each requirement at the review |

## 13. Risks

| Risk | What we do about it |
|---|---|
| A test passes for the wrong reason | Every test is written, and seen to fail, before the feature is built |
| The tests pass on a VM and the site fails for the library | The release is also tried on the library's own server before it is announced |
| A manual check is skipped under pressure of time | The project lead does not tag the release until every check has a name and a date beside it |

## 14. Test cases

Shown here for two of the eleven requirements; the full table follows the same pattern.

| Test case | Requirement and criterion | What is checked | The actual test |
|---|---|---|---|
| TC-007-1 | REQ-007, criterion 1 | Renewing a loan moves its due date on three weeks | `Tests/Loans/test_req_007_renew_a_loan.py`, `test_ac1_renewal_extends_due_date` |
| TC-007-2 | REQ-007, criterion 2 | A second renewal is refused | the same file, `test_ac2_second_renewal_is_refused` |
| M-007-1 | REQ-007, criterion 2 | The page says clearly why the renewal was refused | `Tests/manual-checks.md`, M-007-1 |
| TC-012-1 | REQ-012, criterion 1 | A search for a whole title finds the book | `Tests/Catalogue/test_req_012_search_by_title.py`, `test_ac1_whole_title_is_found` |
| TC-012-2 | REQ-012, criterion 2 | A search for part of a title finds every book that contains it | the same file, `test_ac2_part_of_title_is_found` |
| TC-012-3 | REQ-012, criterion 3 | A title with an apostrophe is found | the same file, `test_ac3_title_with_apostrophe_is_found` |
| M-012-1 | REQ-012, criterion 4 | A search answers within two seconds with 10,000 books loaded | `Tests/manual-checks.md`, M-012-1 |

## 15. Results

From `bash Tests/run-and-summarise.sh` on 2027-03-11, branch `development`, commit `4c1e9a2`:

| Requirement | Test cases | Passed | Failed | Not yet built | Manual checks done |
|---|---|---|---|---|---|
| REQ-007 Renew a loan once | 2 | 2 | 0 | 0 | 1 of 1 |
| REQ-009 Reserve a book that is on loan | 4 | 4 | 0 | 0 | 1 of 1 |
| REQ-012 Search the catalogue by title | 3 | 3 | 0 | 0 | 1 of 1 |
| REQ-019 A reserved book cannot be renewed | 2 | 0 | 0 | 2 | none |
| (the other requirements) | 86 | 80 | 0 | 6 | 5 of 5 |
| **All** | **97** | **89** | **0** | **8** | **8 of 8** |

Result: `OK`. The release passes.

## 16. Approvals

| Role | Name | Date |
|---|---|---|
| QA lead | Margaret | 2027-03-11 |
| Project lead | Grace | 2027-03-11 |
| Client | The librarian | 2027-03-12 |

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
