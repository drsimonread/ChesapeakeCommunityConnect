# Unit Tests: Shelfmark

A "unit test" checks one small piece of the code on its own (a function, a model's method, a form), where an acceptance test checks that the whole site does what a requirement says. The acceptance tests belong to QA and are described in the acceptance test plan; these belong to the developers.

## Running them

```
bash Tests/run-unit-tests.sh
```

It runs every unit test, prints one row for each app, and saves the same table in `Tests/Results/unit-summary.md`. Under it is a second table: how much of each app's code the tests ran (its "coverage").

## What is covered

| Part of the code | Test file | What its tests check |
|---|---|---|
| `loans/models.py`, `Loan.due_date` and `Loan.renew` | `loans/tests/test_models.py` | The due date is three weeks from the loan; a renewal adds three weeks; a second renewal raises `RenewalRefused` |
| `loans/dates.py` | `loans/tests/test_dates.py` | Dates are compared as dates, not as dates and times (the fault in #38) |
| `catalogue/search.py` | `catalogue/tests/test_search.py` | Titles are matched whatever their capitals, with apostrophes, and by part of a title |
| `accounts/forms.py` | `accounts/tests/test_forms.py` | A membership number in the wrong form is refused with a message |

## Coverage

From the same run. Coverage is reported, not targeted: we use it to find code nobody has tested, and never write a test only to raise the figure.

| App | Statements | Run | Branches | Run |
|---|---|---|---|---|
| accounts | 400 | 88% | 90 | 70% |
| catalogue | 560 | 91% | 190 | 78% |
| loans | 540 | 74% | 160 | 52% |
| **All** | **1500** | **84%** | **440** | **67%** |

Notice `loans`: three statements in four are run, but only half of its branches, which is where the renewal rules live.

## What is not covered, and why

- `shelfmark/settings.py`: configuration only. The acceptance tests for the security requirements check what matters in it.
- The templates: what a page shows is checked by the acceptance and browser tests.
- `catalogue/importer.py`, which loads the library's catalogue file: nobody has got to it. It is the riskiest untested code we have (#57).

## Rules we keep

1. New code comes with its unit tests, in the same branch.
2. A fault that is fixed gets a test that fails without the fix.
3. A test never depends on another test having run first.
4. No test uses a real account, a real key or the network.
5. A test's name says what should happen: `test_second_renewal_is_refused`, not `test_renew_2`.
6. Before any branch is merged into `development`, every test is run, the acceptance tests as well as these (`bash Tests/run-and-summarise.sh`, then `bash Tests/run-unit-tests.sh`), and no test that passed before may fail.

## Last run

From `bash Tests/run-unit-tests.sh`:

| App | Tests | Passed | Failed |
|---|---|---|---|
| accounts | 14 | 14 | 0 |
| catalogue | 22 | 22 | 0 |
| loans | 31 | 31 | 0 |
| **All** | **67** | **67** | **0** |

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
