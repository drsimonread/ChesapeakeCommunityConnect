# Write a Test

**Onboarding stage 7 of 7: Working in the team.** When you finish this guide you will have written one acceptance test, from a requirement's acceptance criterion, and one unit test, for a piece of code, and you will know which kind to reach for and when.

A test is a small program that uses the software and checks what comes back. Think of the dipstick in a car's engine: it does not make the engine any better, but it tells you in ten seconds something you could not otherwise know without taking the engine apart, and you can check it again after every journey.

The team keeps two kinds, and you ran both in guide 12.

| | Acceptance test | Unit test |
|---|---|---|
| The question it answers | Does the site do what the requirement says? | Does this piece of code do what I meant? |
| How it looks at the site | From outside, as a user would: it visits a page, fills in a form, and looks at what comes back | From inside: it calls one function, method or form directly |
| Written | Before the feature is built, from the acceptance criterion | With the code, by whoever writes the code |
| Kept by | QA | The developers |
| Where it lives | `Tests/`, one file for each requirement | Beside the code, in each app's `tests` folder, with one test file for each code file |

Notice that an acceptance test knows nothing about how the code is written. That is what lets us write it before the code exists, and what keeps it true when a developer rewrites the code underneath.

If anything does not go as this guide describes, look in **If something goes wrong** at the bottom of this page. **BEWARE:** marks a trap worth reading before you act; see [00 Start here](00-start-here.md) for what each marker means.

## Before you start

You need:

- To have run both sets of tests ([12 Run the project and its tests](12-run-the-project-and-its-tests.md), Part 3).
- A branch for an issue ([18 Take your first issue](18-take-your-first-issue.md)). Tests are work like any other: they belong to an issue, are committed on its branch and are merged in the usual way.
- Some Python. The tests are short, but they are code (see [Training resources](reference-training-resources.md)).

## Part 1: Write an acceptance test

### Step 1: Choose a criterion and decide what kind of check it needs

1. Open `Documentation/Requirements/srs.md` and find the requirement your issue serves.
2. Read one of its numbered acceptance criteria.
3. Ask: could a program decide whether this is true? Sort the criterion by the answer.

| The criterion | Kind of check |
|---|---|
| Says what the site does, shows, saves or refuses | An acceptance test (this part) |
| Happens only in a browser (a click, a page's width, a drawn graph) | A browser test: see `Tests/readme.md` |
| Needs a person's judgement ("the text is the client's") | A manual check: see `Tests/manual-checks.md` |
| Cannot be sorted, because nobody could say when it is met ("the site shall be easy to use") | It is not a criterion yet; take it to the QA lead, who rewrites it and checks the new wording with the client |

That last row matters. If you cannot write a check for a criterion, the fault is in the criterion, not in you.

### Step 2: Choose your examples

One criterion usually needs more than one test, because a rule has an inside and an outside. Look for:

- **The ordinary case:** the thing works when used as intended.
- **The refusal:** the thing is refused when a required part is missing or wrong, and nothing is saved.
- **The edge:** where a criterion names a limit, test exactly at the limit and one step past it.
- **The wrong person:** where a criterion says who may do something, test somebody who may not, by typing the address directly and not only by looking for a missing button.

Critical Thinking: a form hides its "Delete" button from students. Is the site safe? What would a student have to do to delete something anyway, and which of the four kinds of example would find out?

### Step 3: Read a test that already exists

1. In the Explorer, open the `Tests` folder, then the folder for your requirement's part of the site.
2. Open the file for your requirement. Its name is `test_req_`, the requirement's number, and a few words of its title (the requirement's "Tests" line in the specification names it).
3. Read one test from top to bottom.
4. Open `Tests/support.py` and read the comment at the top of each helper the test uses.

Every test has three parts, in this order: "arrange" (set up what the test needs), "act" (do the one thing being tested) and "assert" (check the result), with a blank line between them. Here is the shape:

```python
class Req012SearchByTitle(support.RequirementTest):

    def test_ac2_search_ignores_capital_letters(self):
        """AC 2: a search in lower case finds a title written with capitals."""
        make_the_thing_to_be_found()          # arrange: use the helpers in support.py

        response = self.client.get("/search/", {"q": "reef"})          # act

        self.assertPageHas(response, "Reef restoration")          # assert
```

The helper on the "arrange" line is made up, to show the shape; your repository's real helpers are in `support.py`, and the existing tests show how each is used.

### Step 4: Write yours

1. In the requirement's test file, add a new method to the class.
2. Name it `test_ac`, the criterion's number, and what should be true, in plain words (`test_ac2_search_ignores_capital_letters`). The name is what you will read when it fails.
3. Write one line in triple quotes saying which criterion it checks.
4. Arrange: use the helpers in `support.py` to make the people and data the test needs.
5. Act: do one thing, through `self.client`, the way a browser would (`get` a page, or `post` a form).
6. Assert: check what the user would see (`assertPageHas`, `assertPageLacks`) or what the site saved.
7. Save the file.

Some rules that keep tests trustworthy:

- **One reason to fail.** A test that checks five things tells you little when it fails. Write five tests.
- **Bring your own data.** Each test starts with an empty database and makes what it needs.
- **Invent your people.** Use made-up names and `example.com` addresses. Never put a real person's name, email address or password in a test, and never a real key ([14 Keep secrets out of git](14-keep-secrets-out-of-git.md)).
- **Stay off the network.** A test must give the same answer on a train with no signal.
- **No clocks, no dice.** A test that depends on today's date or on a random number will pass on Tuesday and fail on Wednesday.

Simon says: test through the page, not through the database, wherever you can. It is tempting to check that a row was saved and stop, but the client never sees a row; they see a page, and a row that is saved and never shown is a fault your test just missed.

### Step 5: Watch it fail

1. Run the requirement's tests: `bash Tests/run-tests.sh -k Req012` (with your requirement's number).
2. Read the failure message of your new test.
3. Ask: does it fail because the feature is missing, or because the test is wrong (a misspelt name, a wrong address)?
4. Correct the test until the message describes the missing feature, in words you would be happy to show the developer.

A test you have never seen fail is a test you cannot trust: it might pass whatever the site does.

### Step 6: Mark it "not yet built", and take the mark off later

1. If the feature is not built yet, add the line `@support.not_yet_built` above the test.
2. Run the tests again. The test is now reported as an expected failure, and the run ends in `OK`.
3. When the feature is built and the test passes, delete the `@support.not_yet_built` line. (If you forget, the summary reports the test as "built early", and the run is `NOT OK` until you do.)

We mark tests this way so that the result on `development` is always `OK`. A result of `NOT OK` then means one thing only: something that used to work has broken.

BEWARE: `@support.not_yet_built` hides errors as well as failures. A test that fails because of a typing mistake looks exactly like one that fails because the feature is missing, until you read the message. To read it, run with the mark switched off: `SHOW_NOT_YET_BUILT=1 bash Tests/run-tests.sh -k Req012`.

### Step 7: Tell the specification and the plan

1. In the requirement, check that the "Tests" line names the test file.
2. For a new test file, add a row to the table in `Tests/readme.md`.
3. Add a row for your test case to section 14 of `Documentation/Testing/acceptance-test-plan.md`.
4. Commit the test and the documents together, on your issue's branch, with the issue's number in the message.

## Part 2: Write a unit test

A unit test checks one small piece of your own code, directly. Write one whenever you write or change a function, a model's method or a form, in the same branch as the code.

### Step 1: Find where the app's unit tests live

1. In the Explorer, open the project folder (`cccSite` or `cd_spec_viewer_web`), then the folder of the app you changed.
2. Open its `tests` folder. Each file in it tests one of the app's code files: `test_forms.py` tests `forms.py`, and `test_views.py` tests `views.py`.
3. Open the test file for the code you changed, and read one test. If there is no test file for that code yet, make one in the `tests` folder, named `test_` followed by the code file's name.

BEWARE: Django starts every new app with a single file called `tests.py`. That file is a place to begin, not where our unit tests belong: one file soon holds hundreds of unrelated tests, nobody can find the ones for the code they changed, and two people adding to it at the same time collide. Some of our apps still have only a `tests.py`; issue #344 is to split each into a `tests` folder. An app cannot have both at once, so until that issue is done, add your test to the app's `tests.py`.

### Step 2: Write the test

Here is the shape of a unit test, for an imaginary function `tidy_title` that trims spaces from a title:

```python
from django.test import TestCase

from .titles import tidy_title


class TidyTitleTests(TestCase):
    """tidy_title prepares a title a user typed for saving."""

    def test_spaces_at_both_ends_are_removed(self):
        """Spaces before and after the title are not part of it."""
        typed = "  Reef restoration  "

        tidied = tidy_title(typed)

        self.assertEqual(tidied, "Reef restoration")
```

1. Add a class for the piece of code you are testing, or add a method to the class that already tests it.
2. Name the method for what should happen (`test_spaces_at_both_ends_are_removed`, not `test_tidy_1`).
3. Arrange, act and assert, as before, but call your code directly.
4. Add a test for each way the code can be used wrongly, as well as the ordinary case.
5. Save the file.

### Step 3: Run it

1. Type `bash Tests/run-unit-tests.sh` and press **Enter** or **Return**.
2. Find your app's row in the table, and check that its Passed count has gone up by the number of tests you added, with nothing new under Failed or Error.

### Step 4: Record it

1. Open `Documentation/Testing/unit-tests.md`.
2. Bring the row for your test file up to date: how many tests it has, and what they check.
3. Commit the code, its tests and this document together.

A fault that is fixed gets a test that fails without the fix. That way the same fault cannot come back unnoticed, which is the commonest way for a team to lose a week.

## Using an AI assistant

Copilot is good at writing tests, and it is welcome here. Two cautions. First, read every line it writes: a test that asserts the wrong thing is worse than no test, because it tells you everything is fine. Second, have it write the test from the acceptance criterion, not from the code: a test written from the code checks that the code does what the code does, which it always will.

## If something goes wrong

**`ModuleNotFoundError: No module named 'support'`.** You ran the test file directly. Use the scripts (`bash Tests/run-tests.sh`), which tell Python where `support.py` is.

**My new test does not run at all.** Its name must begin `test_`, it must be inside a class, and the file's name must begin `test_`. Check all three.

**My test passes before the feature is built.** It is not testing what you think. Read it again: the usual cause is an assertion about something that is already on the page for another reason.

**The run says `NOT OK` and lists a test as "built early".** Somebody built the feature (perhaps you). Delete the `@support.not_yet_built` line above that test.

**Every test fails with a database error.** MariaDB is probably not running: see guide 12, "If something goes wrong".

## What to do next

Finish onboarding by looking at the record of everything you have done so far: [21 Check your progress](21-check-your-progress.md).

This guide is the short version. The fuller one, [writing and running tests for your requirements](../Testing/testing-guidelines.md), is in `Documentation/Testing`, with the [acceptance test plan](../Testing/acceptance-test-plan.md) and the [notes on the unit tests](../Testing/unit-tests.md). It adds browser tests, manual checks and what to do with a test an AI wrote.

## Sources

- `Tests/readme.md` and `Tests/support.py`, in your repository
- `Documentation/Testing/acceptance-test-plan.md` and `Documentation/Testing/unit-tests.md`, in your repository
- [Testing in Django (Django documentation)](https://docs.djangoproject.com/en/stable/topics/testing/)

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
