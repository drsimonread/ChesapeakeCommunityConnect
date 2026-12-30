# Requirement Tests

This directory holds the tests that check Chesapeake Community Connect against its specification, `Documentation/Requirements/srs.md`. Every requirement in the specification has one test file here, and every acceptance criterion in a requirement has at least one test in that file. The exceptions are requirements and criteria added to the specification since the tests were written: an issue asks for each of their tests, and the requirement's "Tests" and "Issues" lines name it.

We keep these tests apart from the ones inside the Django apps on purpose. The tests inside an app check how a piece of code works; the tests here check what the client asked for. Think of a building inspector with the architect's plans in hand: the inspector does not care how the builder nailed the frame together, only whether the house has the rooms the plans show.

## Running the tests

1. Open a terminal in the repository's top directory.
2. Type `bash Tests/run-tests.sh` and press Enter.

The script finds the project's virtual environment and runs every test. The last lines of its output look like this:

```
Ran 120 tests in 9.412s

OK (skipped=30, expected failures=20)
```

To run less than everything, add `-k` and part of a name:

| To run | Type |
| --- | --- |
| The tests for one requirement | `bash Tests/run-tests.sh -k Req012` |
| The tests in one directory | `bash Tests/run-tests.sh -k Accounts` |
| One test | `bash Tests/run-tests.sh -k test_ac2_title` |
| Every test, naming each as it runs | `bash Tests/run-tests.sh -v 2` |

Notice that the tests never touch the site's real data: Django makes a separate, empty database for them and removes it afterwards.

Before the first run, the site needs its `.env` file (see `Documentation/Onboarding/11-set-up-your-env-file.md`); without one, Django stops with a message about `DJANGO_SECRET_KEY`. The tests need no Google Maps key: where the site would ask Google to find an address, the tests stand in for Google and answer themselves, so no test uses the network.

## Getting a summary

Two more scripts run tests and then write a table of the results, which is easier to read (and to paste into a report) than Django's single total.

| To get | Type | The table is saved in |
| --- | --- | --- |
| The acceptance tests (the ones in this directory), one row for each requirement | `bash Tests/run-and-summarise.sh` | `Tests/Results/acceptance-summary.md` |
| The unit tests (the ones the developers keep beside the code, in each app), one row for each app, with a second table of how much of each app's code the tests ran (its "coverage", from `coverage.py`; reported, with no figure to reach) | `bash Tests/run-unit-tests.sh` | `Tests/Results/unit-summary.md` |

Each row counts the tests that passed, failed, ended in an error, were "not yet built", were "built early" (marked "not yet built" but passing: take the mark off) or were skipped (checked by hand or in a browser). The last line says `OK` or `NOT OK`.

The tables in `Tests/Results` are not committed, because they change with every run. The QA lead pastes the acceptance summary into the [acceptance test plan](../Documentation/Testing/acceptance-test-plan.md) and the weekly report; the developers paste the unit summary into the [notes on the unit tests](../Documentation/Testing/unit-tests.md).

## Running the browser tests

The tests in `Tests/Browser` are of a different kind. The tests in the other directories ask the site for a page and read the HTML that comes back; they never run a page's scripts or apply its styles. The browser tests start the site on a spare port, open a real browser with no window, and click, type and look, as a visitor would. They find what the others cannot: a button that does nothing when pressed, a page too wide for a phone, a script that stops with an error.

The browser is driven by a library called "Selenium". These tests are slower than the others and need more installed, so they have a script of their own and are left out of `run-tests.sh`.

### Installing what they need (once)

1. Open a terminal on your VM, in the repository's top directory.
2. Activate the project's virtual environment.
3. Type `pip install -r Tests/requirements-browser.txt` and press Enter. This installs Selenium.
4. Type `wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb` and press Enter. This downloads Google Chrome.
5. Type `sudo apt install ./google-chrome-stable_current_amd64.deb` and press Enter. This installs Chrome and the system libraries it needs.
6. Type `google-chrome --version` and press Enter. You should see a version number.
7. Type `rm google-chrome-stable_current_amd64.deb` and press Enter, to remove the download.

Notice that you never see Chrome's window: the tests run it "headless", which is what lets it work on a VM that has no screen. Selenium fetches the small "driver" program that matches your version of Chrome the first time you run the tests, so the first run needs a network connection and is slower.

### Running them

1. Type `bash Tests/run-browser-tests.sh` and press Enter.

| To run | Type |
| --- | --- |
| The tests in one file | `bash Tests/run-browser-tests.sh -k Layout` |
| The tests for one requirement | `bash Tests/run-browser-tests.sh -k req048` |
| Every test in Firefox or Edge (the browser must be installed) | `BROWSER=firefox bash Tests/run-browser-tests.sh` |

Where Selenium or Chrome is missing, every browser test is reported as `skipped`, with the reason.

These tests need no network once the driver has been fetched. The map itself is not tested here: it is drawn by Google Maps, which needs a real key and Google's servers, so the checks on pins stay in `manual-checks.md`.

### What they cover

| File | What it is about | Requirements | Tests |
| --- | --- | --- | --- |
| [`test_browser_help_page.py`](Browser/test_browser_help_page.py) | The help page: questions that open and close, and the contact form | REQ-039, REQ-042 | 5 |
| [`test_browser_journeys.py`](Browser/test_browser_journeys.py) | Journeys: several pages in a row, using the site's own buttons | REQ-012, REQ-017, REQ-018, REQ-022, REQ-027 | 5 |
| [`test_browser_layout.py`](Browser/test_browser_layout.py) | Layout: what a page looks like once the browser has applied its styles | REQ-034, REQ-043, REQ-044, REQ-048 | 5 |
| [`test_browser_script_errors.py`](Browser/test_browser_script_errors.py) | Faults in the pages' own scripts | REQ-049 | 3 |

Each browser test names its requirement in its own name (`test_req048_ac1_...`), because one file here covers criteria from several requirements. In a requirement's own file, a criterion that is checked in a browser has an empty test marked `@support.in_browser(...)`, which is reported as skipped and names the file to look in.

`browser.py` holds the helpers these tests share (`open`, `find`, `wait_until`, `sign_in`, `use_phone_screen`). Read it before you write one.

BEWARE: a page changes while you look at it. A script may fill a table half a second after the page arrives, so a test that looks at once finds nothing. Never use `time.sleep` to wait; say what you are waiting for with `self.wait_until(...)`, which looks again and again until it is true and fails with your message if it never is.

## Reading the results

Each test ends in one of five ways.

| Result | What it means | What to do |
| --- | --- | --- |
| `ok` | The site meets this criterion. | Nothing. |
| `FAIL` or `ERROR` | The site met this criterion before and does not now. | Somebody broke it; find out who (it may be you) and fix it before merging. |
| `expected failure` | The site does not meet this criterion yet. The test carries the mark `@support.not_yet_built`. | Nothing, until you build the feature. |
| `unexpected success` | A test marked "not yet built" now passes, so the feature has been built. The run fails to make sure you notice. | Delete the `@support.not_yet_built` line above the test, and bring the requirement's status up to date. |
| `skipped` | A program cannot check this criterion. A person must (the reason gives the number of a check in [`manual-checks.md`](manual-checks.md)), or a browser test does (the reason names its file), or the criterion is a question the client has not answered. | Do the manual check, run the browser tests, or put the question to the client. |

To see why a "not yet built" test fails, switch the mark off for one run:

```
SHOW_NOT_YET_BUILT=1 bash Tests/run-tests.sh -k Req012
```

BEWARE: a run that ends in `OK` does not mean the site meets the specification. It means nothing that used to work has stopped working. The expected failures and the skipped tests are the list of what is still to do.

## What is where

| Directory | Section of the specification | Requirements |
| --- | --- | --- |
| `Map/` | 4.1, The map | REQ-001 to REQ-011 |
| `Contributing/` | 4.2, Contributing: forums, posts and comments | REQ-012 to REQ-020 |
| `Moderation/` | 4.3, Moderation | REQ-021 to REQ-025 |
| `Accounts/` | 4.4, Accounts | REQ-026 to REQ-032 |
| `ContributorsPage/` | 4.5, The contributors page | REQ-033 to REQ-037 |
| `InformationPages/` | 4.6, Information pages and navigation | REQ-038 to REQ-044 |
| `ExportingData/` | 4.7, Exporting data | REQ-045 |
| `NonFunctional/` | 5, Non-functional requirements | REQ-046 to REQ-049 |
| `Withdrawn/` | 7, Withdrawn requirements | REQ-050 |

`Browser/` holds the tests that drive a real browser; they are arranged by what they do, not by section.

These files sit beside the directories:

- `support.py` holds the helpers every test uses (making users and test data, signing in, the marks). Read it before you write a test.
- `browser.py` holds the helpers for the browser tests.
- `manual-checks.md` holds the checks a person does by hand.
- `run-tests.sh` runs the tests, and `run-browser-tests.sh` runs the browser tests.
- `run-and-summarise.sh` and `run-unit-tests.sh` run tests and write a summary; `summary_runner.py` is the part of them that keeps count.
- `requirements-browser.txt` lists what the browser tests need installed.

Test files are named `test_req_` followed by the requirement's number and a few words of its title. Python cannot import a file with hyphens in its name, which is why these files use underscores where the rest of the repository uses hyphens.

## Which file tests which requirement

| Requirement | Title | Test file |
| --- | --- | --- |
| REQ-001 | Map of the Chesapeake region on the home page | [`test_req_001_map_on_home_page.py`](Map/test_req_001_map_on_home_page.py) |
| REQ-002 | Pins for approved forums | [`test_req_002_pins_for_approved_forums.py`](Map/test_req_002_pins_for_approved_forums.py) |
| REQ-003 | Pin colour shows the project type | [`test_req_003_pin_colour_shows_project_type.py`](Map/test_req_003_pin_colour_shows_project_type.py) |
| REQ-004 | Description of the chosen pin | [`test_req_004_description_of_chosen_pin.py`](Map/test_req_004_description_of_chosen_pin.py) |
| REQ-005 | Several forums at one place | [`test_req_005_several_forums_at_one_place.py`](Map/test_req_005_several_forums_at_one_place.py) |
| REQ-006 | Full view of a forum, with its resources | [`test_req_006_full_view_of_a_forum.py`](Map/test_req_006_full_view_of_a_forum.py) |
| REQ-007 | Filter pins by tag | [`test_req_007_filter_pins_by_tag.py`](Map/test_req_007_filter_pins_by_tag.py) |
| REQ-008 | Filter by who is doing the work and its status | [`test_req_008_filter_by_type_and_status.py`](Map/test_req_008_filter_by_type_and_status.py) |
| REQ-009 | Map starts empty until the visitor chooses | [`test_req_009_map_starts_empty.py`](Map/test_req_009_map_starts_empty.py) |
| REQ-010 | Search forums | [`test_req_010_search_forums.py`](Map/test_req_010_search_forums.py) |
| REQ-011 | Instructions above the map | [`test_req_011_instructions_above_the_map.py`](Map/test_req_011_instructions_above_the_map.py) |
| REQ-012 | Create a forum | [`test_req_012_create_a_forum.py`](Contributing/test_req_012_create_a_forum.py) |
| REQ-013 | Attach pictures, audio or video | [`test_req_013_attach_media.py`](Contributing/test_req_013_attach_media.py) |
| REQ-014 | Say how the contributor is connected to the work | [`test_req_014_connection_to_the_work.py`](Contributing/test_req_014_connection_to_the_work.py) |
| REQ-015 | Public and private forums | [`test_req_015_public_and_private_forums.py`](Contributing/test_req_015_public_and_private_forums.py) |
| REQ-016 | Posts within a forum | [`test_req_016_posts_within_a_forum.py`](Contributing/test_req_016_posts_within_a_forum.py) |
| REQ-017 | Comments and replies | [`test_req_017_comments_and_replies.py`](Contributing/test_req_017_comments_and_replies.py) |
| REQ-018 | Report a post | [`test_req_018_report_a_post.py`](Contributing/test_req_018_report_a_post.py) |
| REQ-019 | Suggest a tag, and add your own | [`test_req_019_suggest_a_tag.py`](Contributing/test_req_019_suggest_a_tag.py) |
| REQ-020 | Reach the site from a QR code | [`test_req_020_qr_codes.py`](Contributing/test_req_020_qr_codes.py) |
| REQ-021 | List of forums waiting for approval | [`test_req_021_forums_waiting_for_approval.py`](Moderation/test_req_021_forums_waiting_for_approval.py) |
| REQ-022 | Approve a forum | [`test_req_022_approve_a_forum.py`](Moderation/test_req_022_approve_a_forum.py) |
| REQ-023 | Deny a forum, with a reason | [`test_req_023_deny_a_forum.py`](Moderation/test_req_023_deny_a_forum.py) |
| REQ-024 | Moderators | [`test_req_024_moderators.py`](Moderation/test_req_024_moderators.py) |
| REQ-025 | Manage the list of tags | [`test_req_025_manage_the_list_of_tags.py`](Moderation/test_req_025_manage_the_list_of_tags.py) |
| REQ-026 | Sign up as a contributor | [`test_req_026_sign_up_as_a_contributor.py`](Accounts/test_req_026_sign_up_as_a_contributor.py) |
| REQ-027 | Sign in | [`test_req_027_sign_in.py`](Accounts/test_req_027_sign_in.py) |
| REQ-028 | Accept or reject account requests | [`test_req_028_accept_or_reject_account_requests.py`](Accounts/test_req_028_accept_or_reject_account_requests.py) |
| REQ-029 | One list of members, with search | [`test_req_029_list_of_members_with_search.py`](Accounts/test_req_029_list_of_members_with_search.py) |
| REQ-030 | Edit a member's details | [`test_req_030_edit_a_members_details.py`](Accounts/test_req_030_edit_a_members_details.py) |
| REQ-031 | Stop a member contributing | [`test_req_031_stop_a_member_contributing.py`](Accounts/test_req_031_stop_a_member_contributing.py) |
| REQ-032 | Confirm a sign-in by email | [`test_req_032_confirm_a_sign_in_by_email.py`](Accounts/test_req_032_confirm_a_sign_in_by_email.py) |
| REQ-033 | List of contributors | [`test_req_033_list_of_contributors.py`](ContributorsPage/test_req_033_list_of_contributors.py) |
| REQ-034 | Browse contributors by letter | [`test_req_034_browse_contributors_by_letter.py`](ContributorsPage/test_req_034_browse_contributors_by_letter.py) |
| REQ-035 | Search contributors | [`test_req_035_search_contributors.py`](ContributorsPage/test_req_035_search_contributors.py) |
| REQ-036 | Contributor profile | [`test_req_036_contributor_profile.py`](ContributorsPage/test_req_036_contributor_profile.py) |
| REQ-037 | Explain what a contributor is | [`test_req_037_explain_what_a_contributor_is.py`](ContributorsPage/test_req_037_explain_what_a_contributor_is.py) |
| REQ-038 | About page | [`test_req_038_about_page.py`](InformationPages/test_req_038_about_page.py) |
| REQ-039 | Frequently asked questions | [`test_req_039_frequently_asked_questions.py`](InformationPages/test_req_039_frequently_asked_questions.py) |
| REQ-040 | Written guide to the map | [`test_req_040_written_guide_to_the_map.py`](InformationPages/test_req_040_written_guide_to_the_map.py) |
| REQ-041 | Tutorial video | [`test_req_041_tutorial_video.py`](InformationPages/test_req_041_tutorial_video.py) |
| REQ-042 | Contact form | [`test_req_042_contact_form.py`](InformationPages/test_req_042_contact_form.py) |
| REQ-043 | Menu on every page | [`test_req_043_menu_on_every_page.py`](InformationPages/test_req_043_menu_on_every_page.py) |
| REQ-044 | Logos | [`test_req_044_logos.py`](InformationPages/test_req_044_logos.py) |
| REQ-045 | Export forum data | [`test_req_045_export_forum_data.py`](ExportingData/test_req_045_export_forum_data.py) |
| REQ-046 | Positive imagery and wording | [`test_req_046_positive_imagery_and_wording.py`](NonFunctional/test_req_046_positive_imagery_and_wording.py) |
| REQ-047 | Simple for a new user | [`test_req_047_simple_for_a_new_user.py`](NonFunctional/test_req_047_simple_for_a_new_user.py) |
| REQ-048 | Works on phones and computers | [`test_req_048_works_on_phones_and_computers.py`](NonFunctional/test_req_048_works_on_phones_and_computers.py) |
| REQ-049 | Works in Google Chrome | [`test_req_049_works_in_google_chrome.py`](NonFunctional/test_req_049_works_in_google_chrome.py) |
| REQ-050 | Standalone program | [`test_req_050_standalone_program.py`](Withdrawn/test_req_050_standalone_program.py) |

## What these tests do not check

- Anything a person has to judge: whether the text is the client's, whether a picture is suitable, how a page looks on a real phone. Those are manual checks.
- Speed, and behaviour under many users at once.
- Other operating systems and real devices. The browser tests use Chrome unless you ask for another browser.
- The live site's own set-up (its keys, its web server, its real database).

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
