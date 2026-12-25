# Requirement Tests

This directory holds the tests that check Chesapeake Community Connect against its specification, `Documentation/Requirements/srs.md`. Every requirement in the specification has one test file here, and every acceptance criterion in a requirement has at least one test in that file.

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

Before the first run, the site needs its `.env` file (see `docs/09a-set-up-your-env-file.md`); without one, Django stops with a message about `DJANGO_SECRET_KEY`. The tests need no Google Maps key: where the site would ask Google to find an address, the tests stand in for Google and answer themselves, so no test uses the network.

## Reading the results

Each test ends in one of five ways.

| Result | What it means | What to do |
| --- | --- | --- |
| `ok` | The site meets this criterion. | Nothing. |
| `FAIL` or `ERROR` | The site met this criterion before and does not now. | Somebody broke it; find out who (it may be you) and fix it before merging. |
| `expected failure` | The site does not meet this criterion yet. The test carries the mark `@support.not_yet_built`. | Nothing, until you build the feature. |
| `unexpected success` | A test marked "not yet built" now passes, so the feature has been built. The run fails to make sure you notice. | Delete the `@support.not_yet_built` line above the test, and bring the requirement's status up to date. |
| `skipped` | A program cannot check this criterion. Either a person must (the reason gives the number of a check in [`manual-checks.md`](manual-checks.md)), or the criterion is a question the client has not answered. | Do the manual check, or put the question to the client. |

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

Three more files sit beside the directories:

- `support.py` holds the helpers every test uses (making users and test data, signing in, the three marks). Read it before you write a test.
- `manual-checks.md` holds the checks a person does by hand.
- `run-tests.sh` runs the tests.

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

- Anything that happens only in the browser (drawing, dragging, colours, layout). Those are manual checks.
- Speed, and behaviour under many users at once.
- Other browsers and devices.
- The live site's own set-up (its keys, its web server, its real database).

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
