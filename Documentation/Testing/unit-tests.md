# Unit Tests: Chesapeake Community Connect

This is a first draft, written for the team from the tests as they stand. The developers keep this document and the unit tests from here on: whoever changes a piece of code updates its tests, and its row here, in the same branch.

A "unit test" checks one small piece of the code on its own (a function, a model's method, a form), where an acceptance test checks that the whole site does what a requirement says. The acceptance tests belong to QA and are described in [the acceptance test plan](acceptance-test-plan.md); these belong to the developers.

## Running them

```
bash Tests/run-unit-tests.sh
```

It runs every unit test, prints one row for each app, and saves the same table in `Tests/Results/unit-summary.md`.

## What is covered

| Test file | Tests | Test classes | What its tests check |
|---|---|---|---|
| `cccSite/Janitor/tests.py` | 10 | `ModerationDashboardTests`, `MemberManagementTests`, `PendingPostReviewTests`, `CommentModerationTests` | [what they check] |
| `cccSite/users/test_sessions.py` | 10 | `SessionTests` | [what they check] |
| `cccSite/users/test_slow_down_guessing.py` | 14 | `SlowDownGuessingTests`, `FormSpamTests`, `ClientIpTests` | [what they check] |
| `cccSite/users/tests.py` | 77 | `UserReportViewTests`, `AccountViewsTest`, `GoogleIdentityLinkTests`, `SignupPasswordTest`, `PasswordChangeTest`, `LoginNextRedirectTests` and others | [what they check] |
| `cccSite/boiler/tests.py` | 11 | `ExternalResourceParser`, `MessageModelTests`, `MessageFormTests`, `PrivacyNoticeTests` | [what they check] |
| `cccSite/mapViewer/tests.py` | 42 | `ProductionFileServingTests`, `MapPostCreationTests`, `MapPostTagsTests`, `PostCommentTests`, `CommentAdminTests`, `GuestPostTests` and others | [what they check] |

## Coverage

`bash Tests/run-unit-tests.sh` prints this table under its summary, from `coverage.py`: how much of each app's code the unit tests ran. "Statements" are the lines that do something; "branches" are the places where the code can go one way or another. Migrations and the tests themselves are left out. This is the table from the run that this first draft was written from; paste a new one in whenever you bring this document up to date.

| App | Statements | Run by the tests | Branches | Run by the tests |
|---|---|---|---|---|
| (project folder) | 7 | 71% | 2 | 100% |
| Janitor | 208 | 84% | 46 | 54% |
| boiler | 57 | 95% | 6 | 83% |
| cccSite | 129 | 89% | 18 | 67% |
| mapViewer | 526 | 86% | 162 | 67% |
| users | 893 | 87% | 280 | 74% |
| **All** | **1820** | **87%** | **514** | **70%** |

Coverage is reported, not targeted: use it to find code nobody has tested, and never write a test only to raise the figure.

## What is not covered, and why

- [Each part of the code with no unit tests, and the reason: it is only configuration, an acceptance test covers it, or nobody has got to it.]

## Rules we keep

1. New code comes with its unit tests, in the same branch.
2. A fault that is fixed gets a test that fails without the fix.
3. A test never depends on another test having run first.
4. No test uses a real account, a real key or the network.
5. A test's name says what should happen: `test_second_renewal_is_refused`, not `test_renew_2`.
6. Before any branch is merged into `development`, every test is run, the acceptance tests as well as these (`bash Tests/run-and-summarise.sh`, then `bash Tests/run-unit-tests.sh`), and no test that passed before may fail.

## Last run

From `bash Tests/run-unit-tests.sh`:

| App | Tests | Passed | Failed | Error | Not yet built | Built early | Skipped |
|---|---|---|---|---|---|---|---|
| Janitor | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| account | 101 | 101 | 0 | 0 | 0 | 0 | 0 |
| boiler | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| mapViewer | 42 | 41 | 0 | 1 | 0 | 0 | 0 |
| **All** | **164** | **163** | **0** | **1** | **0** | **0** | **0** |

Result: `NOT OK`.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
