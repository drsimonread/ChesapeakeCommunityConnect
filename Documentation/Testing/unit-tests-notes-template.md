# Unit Tests: [Project]

[Replace every passage in square brackets, and delete this line. The developers keep this document and the unit tests; whoever changes a piece of code updates its tests and its row here in the same branch.]

A "unit test" checks one small piece of the code on its own (a function, a model's method, a form), where an acceptance test checks that the whole site does what a requirement says. The acceptance tests belong to QA and are described in the acceptance test plan; these belong to the developers.

## Running them

```
bash Tests/run-unit-tests.sh
```

It runs every unit test, prints one row for each app, and saves the same table in `Tests/Results/unit-summary.md`. Under it is a second table: how much of each app's code the tests ran (its "coverage").

## What is covered

| Part of the code | Test file | What its tests check |
|---|---|---|
| `[app/module]` | `[app/tests/test_x.py]` | [in a sentence] |

## Coverage

[Paste the coverage table from the last run. Coverage is reported, not targeted: use it to find code nobody has tested, and never write a test only to raise the figure.]

## What is not covered, and why

- [the part, and the reason: it is only configuration, it is covered by an acceptance test, nobody has got to it]

## Rules we keep

1. New code comes with its unit tests, in the same branch.
2. A fault that is fixed gets a test that fails without the fix.
3. A test never depends on another test having run first.
4. No test uses a real account, a real key or the network.
5. A test's name says what should happen: `test_second_renewal_is_refused`, not `test_renew_2`.
6. Before any branch is merged into `development`, every test is run, the acceptance tests as well as these (`bash Tests/run-and-summarise.sh`, then `bash Tests/run-unit-tests.sh`), and no test that passed before may fail.

## Last run

[Paste the summary table of the last run, without its date or commit: the repository's history has those.]
