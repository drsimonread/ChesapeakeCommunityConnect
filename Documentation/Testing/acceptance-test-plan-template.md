# Acceptance Test Plan: [Project]

**Plan identifier:** ATP-[project]-[year]
**Prepared by:** [the QA lead, and anyone who helped]
**For release:** [version]

[Replace every passage in square brackets, and delete this line. The plan follows the traditional layout of a test plan (IEEE 829). It does not repeat the requirements or the tests; it refers to them, so keep its references in step with `Documentation/Requirements/srs.md` and `Tests`.]

## 1. Introduction

[One paragraph: what this plan covers (acceptance testing of which release, against which specification), and who reads it (the client, the team, the instructor).]

## 2. References

| Document | Where |
|---|---|
| Software requirements specification | `Documentation/Requirements/srs.md` |
| The acceptance tests | `Tests/` |
| How to run them | `Tests/readme.md` |
| The manual checks | `Tests/manual-checks.md` |
| The unit tests and their notes | [path] |

## 3. Test items

[What is being tested: the application, at which branch or tag, on which server.]

## 4. Features to be tested

[The requirements this plan covers, by identifier. "Every requirement in sections 4 and 5 of the specification whose card is at Ready or beyond" is a fair answer.]

## 5. Features not to be tested

[What is left out, and why: requirements still in Draft, anything that depends on a service we cannot reach, anything a unit test already covers better.]

## 6. Approach

[How the testing is done:]

- **Automatic acceptance tests:** [which tool, how they are named for their requirements, when they are run]
- **Browser tests:** [what they cover that the others cannot, and on which browsers]
- **Manual checks:** [which things only a person can judge, and when they are repeated]
- **Accessibility:** [how WCAG 2.1 AA is checked: an automatic checker, and a check by hand with keyboard and screen reader]

## 7. Pass and fail criteria

- **A test case passes** when [the automatic test passes, or the manual check's expected result is seen].
- **A requirement passes** when [every one of its test cases passes].
- **The release passes** when [for example: every requirement to be released passes, no test that passed in the last release now fails, and the run ends in `OK`].

These criteria guide the decision to release; they do not forbid one. The project lead may release a version that does not yet meet every requirement, provided it is secure and runs, and the release notes then list what is missing.

## 8. Suspension and resumption

[When testing stops (for example, `development` does not start) and what has to be true before it starts again.]

## 9. Test deliverables

- This plan.
- The tests themselves, in `Tests/`.
- The summary written by `[the script]` for each run.
- The record of manual checks.

## 10. Testing tasks and schedule

| Task | Who | When |
|---|---|---|
| Write acceptance tests for each Agreed requirement | QA | Before the requirement is made Ready |
| Run the whole suite | QA lead | [every class, and before each review] |
| Do the manual checks | [who] | [before each release] |
| Update this plan | QA lead | [when a requirement is added, changed or withdrawn] |

## 11. Environment

[What is needed to run the tests: the VM, the database, the browser and driver, any test data, any accounts.]

## 12. Responsibilities

| Role | Responsible for |
|---|---|
| QA lead | This plan, the acceptance tests, the summary of each run |
| Developers | The unit tests and their notes; fixing what the acceptance tests find |
| Project lead | Deciding when to release, with section 7 as the guide, and telling the QA lead when it is done |
| Client | Accepting or rejecting each requirement at the review |

## 13. Risks

| Risk | What we do about it |
|---|---|
| [for example: a test passes for the wrong reason] | [each test is seen to fail before the feature is built] |

## 14. Test cases

One row for each acceptance criterion. The identifier joins the requirement and the criterion: TC-007-2 is REQ-007, criterion 2. Manual checks are numbered M-007-1 and so on.

| Test case | Requirement and criterion | What is checked | The actual test |
|---|---|---|---|
| TC-[nnn]-[n] | REQ-[nnn], criterion [n] | [one line] | `Tests/[directory]/[file]`, `[test method]` |

## 15. Results

[Paste the summary from the last run of `[the script]`, with its date, the branch and the commit.]

## 16. Approvals

| Role | Name | Date |
|---|---|---|
| QA lead | | |
| Project lead | | |
| Client | | |
