# Writing and Running Tests for Your Requirements

A "test" is a small program that does one thing to your software and checks the result against an answer you worked out beforehand. This guide gives your team a routine for turning each acceptance criterion in the specification into tests, for running them, and for keeping them true as the requirements change.

Think of checking a kitchen scale with a bag of sugar. The bag says 1 kg, so you put it on the scale and read the dial. You already know the answer; what you are finding out is whether the scale agrees. A test is the bag of sugar: an input whose right answer you know before the software says anything. Obviously, a bag with no weight printed on it tells you nothing, and neither does a test whose expected answer you copied from whatever the software happened to print.

BEWARE: a test that passes proves very little on its own. A test you have never seen fail may be unable to fail, and a test that cannot fail checks nothing. This guide asks you, more than once, to watch a test fail before you trust it.

## Before you start

You need:

- Your team's specification, `Documentation/Requirements/srs.md`.
- The companion guide, ["Finding, Writing and Checking Requirements with Your Client"](../Requirements/requirements-guidelines.md), which explains what a requirement and an acceptance criterion are and how they are agreed; this guide starts where that one's Step 10 leaves off.
- The `Tests` directory in your team's repository, and its `readme.md`, which says how to run the tests and how to read the results.
- `Tests/support.py`, the helpers every test uses. Read it once, top to bottom, before you write a test; it is short.
- An issue for the work, and your branch for that issue (`issue_number-username`).

## Four kinds of check

Your repository has four kinds of check, and each has its own place.

| Kind | What it checks | Where it lives | Who writes it |
|---|---|---|---|
| Requirement test | That the site does what one acceptance criterion says | `Tests/`, one file for each requirement | The QA lead, before the feature is built |
| Unit test | That one piece of code (a function, a form) works | Inside the Django app, in its `tests` folder, with one test file for each code file (`test_forms.py` tests `forms.py`) | The developer, with the code |
| Browser test | What happens only in a browser: a click, a script, a page's width, a drawn graph | `Tests/Browser/` | The QA lead |
| Manual check | What only a person can judge (whether text is the client's, whether a picture is suitable) | `Tests/manual-checks.md` | The QA lead |

Notice that a requirement test knows nothing about how the code is written. It visits a page, fills in a form or signs in, as a user would, and looks at what comes back. That is what lets us write it before the code exists, and what keeps it true when a developer rewrites the code underneath.

Aside: testers call a requirement test an "acceptance test", because it checks an acceptance criterion. The two names mean the same thing here.

## How testing fits an iteration

| When | What happens | Who |
|---|---|---|
| The requirement becomes Agreed | Its acceptance criteria are turned into tests, which fail because nothing is built | QA lead |
| The tests exist and the issues are raised | The requirement becomes Ready | QA lead |
| During the iteration | The developer writes code until the requirement's tests pass, and adds unit tests for the code | Developer |
| Before every merge into `development` | The whole suite is run; nothing that passed before may fail | Whoever is merging |
| The requirement's tests pass on `development` | The requirement becomes Built, and its manual checks are done | QA lead |
| At the iteration review | The client sees it working; the requirement becomes Verified | Client, with the QA lead |

## Part 1: From an acceptance criterion to a test

### Step 1: Decide what kind of check the criterion needs

1. Open the requirement in the specification.
2. Read one acceptance criterion.
3. Ask: could a program decide whether this is true? Sort the criterion by the answer.

| The criterion | Kind of check | Example |
|---|---|---|
| Says what the site does, shows, saves or refuses | A test | "A comment requires a body." |
| Happens only in the browser, and a program could tell (a click, a width, a drawn line) | A browser test (Part 4) | "Each run starts with a different colour." |
| Needs a person's judgement | A manual check (Part 3) | "The text is the client's." |
| Is a question in square brackets | Nothing yet: a placeholder marked `@support.open_question` | "[Open question for the client: ...]" |
| Cannot be sorted, because nobody could say when it is met | It is not a criterion yet; the QA lead rewrites it and checks the new wording with the client | "The site shall be easy to use." |

That last row matters. If you cannot write a check for a criterion, the fault is in the criterion, not in you.

### Step 2: Choose your examples

One criterion usually needs more than one test, because a rule has an inside and an outside. For each criterion, look for:

- **The ordinary case.** The thing works when used as intended.
- **The refusal.** The thing is refused when a required part is missing or wrong, and nothing is saved.
- **The edge.** Where a criterion names a limit, test exactly at the limit and one step past it (a description of 2,000 characters is accepted; one of 2,001 is refused).
- **The wrong person.** Where a criterion says who may do something, test somebody who may not: signed out, an ordinary member, a banned member. Try them by typing the address directly, not only by looking for a missing button.

Critical Thinking: a form hides its "Delete" button from students. Is the site safe? What would a student have to do to delete something anyway, and which of the four kinds of example above would find out?

### Step 3: Write the test

Every test has three parts, in this order: "arrange" (set up what the test needs), "act" (do the one thing being tested) and "assert" (check the result). We leave a blank line between the parts so that a reader can see them.

Here is a real test from Chesapeake Community Connect, for the criterion "A comment requires a body" (REQ-017). CDSpecCollab's helpers have different names (`make_user`, `make_run`); the shape is the same.

```python
class Req017CommentsAndReplies(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        self.forum = support.make_forum("Reef restoration", author=self.member)
        self.url = self.forum.get_absolute_url

    def test_ac1_comment_without_a_body_is_refused(self):
        """AC 1: an empty comment is not saved."""
        support.sign_in(self.client, self.member)

        self.client.post(self.url, {"action": "comment", "content": ""})

        self.assertEqual(PostComment.objects.count(), 0)
```

To write your own:

1. Open the requirement's test file (the specification's "Tests" line names it). For a new requirement, copy a neighbouring file and rename it `test_req_`, the requirement's number, and a few words of its title, with underscores.
2. Name the class `Req`, the number, and the title in capitalised words.
3. Name the test `test_ac`, the criterion's number, and what should be true, in plain words. The name is what you will read when it fails at 2 a.m.
4. Write one line in triple quotes saying which criterion it checks.
5. Arrange: use the helpers in `support.py` to make the people and data the test needs. Put what several tests share in `setUp`.
6. Act: do one thing, through `self.client`, the way a browser would (`get` a page, `post` a form).
7. Assert: check what the user would see (`assertPageHas`, `assertPageLacks`) or what the site saved.

Some rules that keep tests trustworthy:

- **One reason to fail.** A test that checks five things tells you little when it fails. Write five tests.
- **Bring your own data.** Each test starts with an empty database and makes what it needs. Never rely on data another test made, or on your own database.
- **Invent your people.** Use made-up names and `example.com` addresses. Never put a real person's name, email address or password in a test, and never a real key (see [guide 14, "Keep secrets out of git"](../Onboarding/14-keep-secrets-out-of-git.md)).
- **Stay off the network.** A test must give the same answer on a train with no signal. Where the site would call another service (Google Maps, an email server), the test stands in for it; `support.py` and the existing tests show how.
- **No clocks, no dice.** A test that depends on today's date or on a random number will pass on Tuesday and fail on Wednesday.
- **Comment the why.** Say what a helper is for and why a test exists, and anything a reader could not see at a glance. Give loop variables real names (`for page in pages`, never `for i in ...`).

Simon says: test through the page, not through the database, wherever you can. It is tempting to check that a row was saved and stop, but the client never sees a row; they see a page, and a row that is saved and never shown is a fault your test just missed.

### Step 4: Watch it fail

1. Run the requirement's tests: `bash Tests/run-tests.sh -k Req017`.
2. Read the failure message of your new test.
3. Ask: does it fail because the feature is missing, or because the test is wrong (a misspelt name, a wrong address)?
4. Correct the test until the message describes the missing feature, in words you would be happy to show the developer.
5. Add the line `@support.not_yet_built` above the test.
6. Run the tests again.

The test is now reported as an "expected failure", and the run ends in `OK`. We mark the test this way so that the suite on `development` is always green: a red result then means one thing only, that something which used to work has broken.

BEWARE: `@support.not_yet_built` hides errors as well as failures. A test that fails because of a typing mistake looks exactly like one that fails because the feature is missing, until you read the message. To read it, run with the mark switched off: `SHOW_NOT_YET_BUILT=1 bash Tests/run-tests.sh -k Req017`.

Where a criterion's feature has no page or form at all, there is nothing for a test to call. Write the test anyway, with one line in it, `support.nothing_to_test_yet(self, "...")`, saying what is missing. Whoever builds the feature replaces that line with real tests first.

### Step 5: Tell the specification

1. In the requirement, set the "Tests" line to the test file's path, and the numbers of any manual checks.
2. For a new test file, add a row to the table in `Tests/readme.md`.
3. Commit the tests and the specification together, on your issue's branch, with the issue's number in the message.
4. Merge your branch into `development` as usual ([guide 16](../Onboarding/16-merge-your-branch-into-development.md)).
5. When every criterion has its tests and the issues are raised, the QA lead moves the requirement's card on the board to Ready.

## Part 2: Making the tests pass

This part is for the developer who builds the requirement.

1. Run the requirement's tests with the mark switched off, to see what is asked for: `SHOW_NOT_YET_BUILT=1 bash Tests/run-tests.sh -k Req017`.
2. Read the first failing test and its message.
3. Write the least code that makes that one test pass.
4. Run the tests again.
5. Repeat from step 2 until none fails.
6. Run the tests without the switch. Each test you satisfied is now reported as an "unexpected success", and the run fails; that is the suite asking you to confirm.
7. Delete the `@support.not_yet_built` line above each of those tests.
8. Add unit tests, in the app's `tests` folder, for any code whose corners the requirement tests do not reach.
9. Run the whole suite, and the app's own tests (`python manage.py test` in the project directory), before you merge.

Simon says: never change a test to make it pass. If you think the test is wrong, or the requirement is, take it to the QA lead. A test that is bent to fit the code checks the code against itself, which is the scale weighing its own dial.

Notice that "the least code" in step 3 is meant seriously. Code that no test asks for is code nobody agreed to, and nobody will notice when it breaks.

## Part 3: Manual checks

A manual check is a test that a person runs. It deserves the same care, because a vague one ("check the map looks right") gives a different answer from every tester.

To write one:

1. Give it the next number for its requirement (`M-017-2`: M, the requirement's number, the check's number).
2. Write numbered steps, one action each, that somebody new to the project could follow.
3. Finish with one line beginning "Expect:", saying what the tester should see. It must be something two testers would agree on.
4. Add it to `Tests/manual-checks.md`, under its section.
5. In the requirement's test file, add an empty test for the criterion, marked `@support.manual("M-017-2")`, so that the check appears (as "skipped") every time the tests run and cannot be forgotten.

To do one, follow `Tests/manual-checks.md`: do the steps, compare with "Expect", and record the result in a comment on the requirement's issue (the check's number, the date in the form 2027-02-10, your username, pass or fail, and what you saw).

Manual checks are done when a requirement becomes Built, and again before each release to `main`, because nothing else would notice if one stopped being true.

Before you write a manual check, ask whether a program could do it by driving a browser (Part 4). A check a person must repeat every iteration is a check that will one day be skipped.

## Part 4: Browser tests

A "browser test" starts your site, opens a real web browser with no window, and clicks, types and looks, as a visitor would.

Think of the difference between reading the script of a play and watching it performed. The tests in Part 1 read the script: they ask the site for a page and check the words that come back. They are fast, and they catch a wrong line at once. But a script cannot tell you that an actor walked into the scenery. A page's scripts and styles only do anything when a browser runs them, so a button that does nothing when pressed, a page too wide for a phone and a graph that is never drawn all read perfectly well on paper. A browser test watches the performance.

The browser is driven by a library called "Selenium". Your test tells Selenium what to do ("find the button, click it"), and Selenium passes that to the browser through a small program called a "driver".

### When to write one

Write a browser test only for what the other tests cannot see:

- **A script's work.** A table a script fills in, a graph it draws, a form in several steps, an answer that folds and unfolds.
- **Layout.** Whether a page fits a phone; where something sits on the page.
- **The keyboard and the pointer.** Whether a control can be reached and used with the keyboard; what appears under the pointer.
- **A journey.** Several pages in a row, using the site's own buttons, so that a missing or miswired button fails.
- **Faults in scripts.** Whether any page's script stops with an error.

Simon says: keep browser tests few. Rules, permissions and what is saved belong in the tests of Part 1, which run in a small fraction of the time and never fail because a page was slow. A browser test that repeats one of those is a slower copy of a test you already have.

### Install what they need (once)

1. Open a terminal on your VM, in the repository's top directory.
2. Activate the project's virtual environment.
3. Type `pip install -r Tests/requirements-browser.txt` and press Enter. This installs Selenium.
4. Type `wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb` and press Enter. This downloads Google Chrome.
5. Type `sudo apt install ./google-chrome-stable_current_amd64.deb` and press Enter. This installs Chrome and the system libraries it needs.
6. Type `google-chrome --version` and press Enter. You should see a version number.
7. Type `rm google-chrome-stable_current_amd64.deb` and press Enter, to remove the download.

Notice that you never see Chrome's window. The tests run it "headless" (with no window), which is what lets it work on a VM that has no screen. The first time you run the tests, Selenium fetches the driver that matches your version of Chrome, so the first run needs a network connection and takes longer.

### Run them

1. Type `bash Tests/run-browser-tests.sh` and press Enter.

| To run | Type |
|---|---|
| The tests in one file | `bash Tests/run-browser-tests.sh -k Layout` |
| The tests for one requirement | `bash Tests/run-browser-tests.sh -k req017` |
| Every test in Firefox or Edge (the browser must be installed) | `BROWSER=firefox bash Tests/run-browser-tests.sh` |

The results read as they do for the other tests (`ok`, `FAIL`, `expected failure`, `skipped`). Where Selenium or Chrome is missing, every browser test is skipped, and the reason says so. `bash Tests/run-tests.sh` leaves the browser tests out, so the quick run stays quick; run both before you merge.

BEWARE: CDSpecCollab's pages load their table and graph libraries from other web sites, so its browser tests need a network connection every time, not only the first.

### Write one

A browser test has the same three parts as any other. Here is a real one from Chesapeake Community Connect, for "choosing a question opens its answer" (REQ-039):

```python
class BrowserHelpPage(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.open(reverse("boiler:help"))

    def test_req039_ac1_a_question_can_be_chosen_with_the_keyboard(self):
        """REQ-039, AC 1, with REQ-048, AC 2: Enter opens the answer of the question that has the focus."""
        question = self.find(".faq-card button.accordion")
        answer = self.find(".faq-card .panel")

        question.send_keys(Keys.ENTER)

        self.wait_until(lambda: self.height_of(answer) > FOLDED, "the answer to open")
```

To write your own:

1. Read `Tests/browser.py`, which holds the helpers (`open`, `find`, `find_all`, `wait_until`, `sign_in`, `use_phone_screen`, `script_errors`).
2. Open the file in `Tests/Browser` that fits (layout, journeys, a particular page), or start a new one named `test_browser_` and its subject.
3. Base the class on `browser.BrowserTest`.
4. Name the test `test_req`, the requirement's number, `_ac`, the criterion's number, and what should be true. One file here covers several requirements, so the number goes in each test's name.
5. Arrange: make the data with the helpers in `support.py`, then `self.open(...)` the page.
6. Act: find the control a visitor would use, and click it or type into it.
7. Assert: wait for what the visitor would then see.
8. In the requirement's own test file, add an empty test for the criterion marked `@support.in_browser("test_browser_...")`, so the requirement's file still lists every criterion.
9. Run it, and watch it fail first (Step 4 of Part 1 applies here too).

Three rules, each learnt the hard way by somebody:

- **Wait; never sleep.** A page changes while you look at it: a script may fill a table half a second after the page arrives. A test that looks at once finds nothing, and one that uses `time.sleep(2)` is slow when the page is quick and still fails when the page is slower than two seconds. Say what you are waiting for with `self.wait_until(...)`, which looks again and again until it is true, and fails with your message if it never is.
- **Find things by what stays the same.** Find a control by its `id` or `name`, not by its position on the page or its colour. If the control you need has nothing steady to find it by, ask the developer to give it an `id`; it costs them one line.
- **Ask the page, not the picture.** A test cannot see a graph, but it can ask the graph library how many lines it drew and with which numbers. `self.script(...)` runs a line of JavaScript in the page and hands you the answer.

Aside: as the browser tests grow, the lines that find things on a page start to repeat. The usual cure is a "page object": one small class for each page, which knows where the page's controls are, so that a change to the page is corrected in one place. Selenium's own documentation describes the pattern (see Sources), and the Selenium tests an earlier class wrote for Chesapeake Community Connect, still on its `main` branch in `cccSite/tests/e2e`, are built that way.

### What stays manual

A browser test cannot judge whether words are the client's or whether a picture is suitable, and it does not hold a real phone. Chesapeake Community Connect's map also stays manual: Google draws it, which needs a real key and Google's servers, and a test that depends on somebody else's service fails for reasons that are not yours.

## Part 5: When things change

Requirements arrive and change in stages, so tests do too.

### When a requirement changes

1. Change the specification first (the SRS guide says how, for each stage).
2. Change the tests to match, before any code changes.
3. Run them, and watch the changed tests fail.
4. Then change the code.

### When an open question is answered

1. Write the answer into the requirement as a criterion.
2. Replace the placeholder test marked `@support.open_question` with real tests for the new criterion (Part 1).

### When a requirement is withdrawn

1. Keep its test file, so the list of requirements has no hole.
2. Replace its tests with a single skipped test that says it was withdrawn (see the withdrawn requirement's file in Chesapeake Community Connect for the pattern).

### When somebody finds a fault

1. Raise an issue for it.
2. Before touching the code, write a test that shows the fault: it fails now, and will pass when the fault is gone.
3. Decide where the test belongs. If the fault breaks an acceptance criterion, it goes in that requirement's file. If no criterion covers it, tell the QA lead: either the specification has a gap, or the fault is in the code alone and wants a unit test.
4. Correct the code.
5. Run the test, and the whole suite.

The test stays for good. Faults come back, usually at the worst moment, and a test is a tripwire across the path they took last time.

### When a test fails on `development`

Somebody merged something that broke it. The rule is the one you know: you break it, you fix it.

1. Find the merge that broke it (`git log` on `development`; run the test before and after the merge you suspect).
2. Tell that person at once.
3. The fix comes before any new work, because every later merge is now being tested against a broken suite.

## Using an AI assistant

Whatever the course's rules on AI allow, a test an assistant wrote is checked exactly like one you wrote: read every line, run it, and watch it fail for the right reason. Two things to look for in particular. An assistant that is shown the code tends to write tests of what the code does, not of what the client asked for, so give it the acceptance criterion, not the code. And an assistant is very good at producing tests that cannot fail.

## Who does what

| Role | In testing |
|---|---|
| QA lead | Makes sure every criterion can be checked; settles what a criterion means when a test raises the question, asking the client where it is not clear. Writes the requirement tests, browser tests and manual checks before the feature is built; runs the suites and the manual checks; changes a requirement to Ready and to Built |
| Developer | Helps the QA lead to write the requirement tests; makes the requirement's tests pass; writes unit tests for the code; removes the "not yet built" marks; runs the whole suite before merging |
| Project lead | Releases to `main` only when the suite passes and the manual checks for the release are recorded |
| Everybody | Fixes what they break |

## If something goes wrong

| What you see | What it means | What to do |
|---|---|---|
| `DJANGO_SECRET_KEY is not set` | The project has no `.env` file | Follow [guide 11, "Set up your `.env` file"](../Onboarding/11-set-up-your-env-file.md) |
| A database error before any test runs (CDSpecCollab) | PostgreSQL is not running, or your database user may not create a database | Start PostgreSQL; check the user in your `.env` file |
| `unexpected success` and the run fails | A "not yet built" test now passes | Delete its `@support.not_yet_built` line |
| A test passes alone and fails in the whole suite | It depends on something another test left behind | Make the test create everything it needs; check it calls `super().setUp()` |
| Every browser test is `skipped` | Selenium or Chrome is not installed, or the browser did not start | Read the reason beside "skipped"; follow "Install what they need" in Part 4 |
| `Gave up waiting for ...` in a browser test | What the test waited for never appeared | Run the site yourself and do the same steps by hand; then check the selector in the test |
| CDSpecCollab's browser tests all give up waiting for the table or the graph | No network, so the page could not load its libraries | Check the VM's connection and run them again |
| A failure message hundreds of lines long | The test used Django's `assertContains`, which prints the whole page | Use `assertPageHas` from `support.py` |
| A "not yet built" test you believe should pass | The test may be failing for a different reason | Run it with `SHOW_NOT_YET_BUILT=1` and read the message |

## Before you merge: a checklist

- [ ] Every criterion I touched has a test, a manual check or an open-question placeholder.
- [ ] I have seen each new test fail, and read why.
- [ ] No test uses a real person's details, a real key or the network.
- [ ] Each test's name says what should be true, and its first line names the criterion.
- [ ] The requirement's "Tests" line, and the table in `Tests/readme.md`, are up to date.
- [ ] `bash Tests/run-tests.sh` ends in `OK`.
- [ ] `bash Tests/run-browser-tests.sh` ends in `OK`, if I touched a page, a script or a style.
- [ ] The app's own tests still pass.

## What to do next

Read `Tests/readme.md` in your team's repository, run the suite once, and then read the tests for one requirement you know well alongside its acceptance criteria. Reading good tests is the quickest way to learn to write them.

## Sources

- Kent Beck, "Test-Driven Development: By Example", Addison-Wesley, 2002.
- Glenford J. Myers, "The Art of Software Testing", Wiley, 1979.
- Django Software Foundation, "Testing in Django", [docs.djangoproject.com/en/4.2/topics/testing](https://docs.djangoproject.com/en/4.2/topics/testing/).

For browser tests and Selenium:

- Selenium, "Getting started": installing Selenium and writing a first script, with examples in Python. [selenium.dev/documentation/webdriver/getting_started](https://www.selenium.dev/documentation/webdriver/getting_started/).
- Selenium, "Finding elements reliably": how to choose a selector that survives changes to the page. [selenium.dev/documentation/guides/finding_elements](https://www.selenium.dev/documentation/guides/finding_elements/).
- Selenium, "Page object models": the pattern described in Part 4. [selenium.dev/documentation/test_practices/encouraged/page_object_models](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/).
- Selenium, "Selenium Manager": how Selenium finds the driver for your browser, for when that goes wrong. [selenium.dev/documentation/selenium_manager](https://www.selenium.dev/documentation/selenium_manager/).
- Selenium, "Selenium Client Driver": the reference for every Python command. [selenium.dev/selenium/docs/api/py](https://www.selenium.dev/selenium/docs/api/py/).
- Django Software Foundation, "Testing tools", the section on `LiveServerTestCase`: how Django starts the site for a browser test. [docs.djangoproject.com/en/6.0/topics/testing/tools](https://docs.djangoproject.com/en/6.0/topics/testing/tools/).

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
