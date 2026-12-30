# Acceptance Test Plan: Chesapeake Community Connect

**Plan identifier:** ATP-ChesapeakeCommunityConnect-2027
**Prepared by:** a first draft, written for the team from the tests as they stand; the QA lead checks it, corrects it and keeps it from here on
**For release:** the next release to `main`

This plan follows the traditional layout of a test plan (IEEE 829). It does not repeat the requirements or the tests; it refers to them, so keep its references in step with `Documentation/Requirements/srs.md` and `Tests`.

## 1. Introduction

This plan says how we check that Chesapeake Community Connect does what its specification says. It covers acceptance testing only: each test checks one acceptance criterion of one requirement, from the outside, as a user or the client would. It is written for the client, who needs to know what "tested" means when we say it; for the team; and for the instructor.

The unit tests, which check small pieces of the code on their own, belong to the developers and are described in [the notes on the unit tests](unit-tests.md).

## 2. References

| Document | Where |
|---|---|
| Software requirements specification | [`Documentation/Requirements/srs.md`](../Requirements/srs.md) |
| The requirements board | [19 Use the requirements board](../Onboarding/19-use-the-requirements-board.md) |
| The acceptance tests | [`Tests/`](../../Tests) |
| How to run and read them | [`Tests/readme.md`](../../Tests/readme.md) |
| The manual checks | [`Tests/manual-checks.md`](../../Tests/manual-checks.md) |
| The unit tests and their notes | [`unit-tests.md`](unit-tests.md) |

## 3. Test items

The Chesapeake Community Connect web application (a site that maps environmental work around the Chesapeake Bay), on the `development` branch, running on a team VM as the set-up guides in `Documentation/Onboarding` describe.

## 4. Features to be tested

Every requirement in the specification that has a test or a manual check: 50 of the 52 requirements. Section 14 lists each test case against its requirement and criterion.

A test for a requirement that nobody has built yet is marked "not yet built". It is still run, and is expected to fail until the feature exists; this is how the plan covers requirements at every stage of the board.

## 5. Features not to be tested

- REQ-051 (Change a forum after it is created): no test and no manual check.
- REQ-052 (Meets WCAG 2.1 at level AA): no test and no manual check.
- Sending real email, and signing in through outside services: the tests check what the site does, not that another service delivers.
- [The QA lead adds anything else left out, with the reason.]

## 6. Approach

- **Automatic acceptance tests:** Django's test runner. There is one file for each requirement (named for it, for example `test_req_007_...py`) and at least one test for each criterion (named `test_ac1_...`, `test_ac2_...`).
- **Browser tests:** Selenium, for what only a real browser shows (the files in `Tests/Browser`: `test_browser_help_page.py`, `test_browser_journeys.py`, `test_browser_layout.py`, `test_browser_script_errors.py`). They run in Chrome unless another browser is chosen; `Tests/readme.md` says how.
- **Manual checks:** 28 checks that need a person's judgement, each numbered for its requirement and criterion (`M-007-1`), in `Tests/manual-checks.md`. [Say who does them, and when.]
- **Accessibility:** the site must meet WCAG 2.1 AA. [Say how each page is checked: an automatic checker, and by hand with the keyboard alone and with a screen reader.]

## 7. Pass and fail criteria

- **A test case passes** when its automatic test passes, or the expected result of its manual check is seen and recorded.
- **A requirement passes** when every one of its test cases passes.
- **A run is `OK`** when no test fails, none ends in an error, and no test marked "not yet built" passes unnoticed.

These criteria guide the decision to release; they do not forbid one. The project lead may release a version that does not yet meet every requirement, provided it is secure and runs, and the release notes then list what is missing.

## 8. Suspension and resumption

Testing stops if `development` does not start or its migrations fail. It starts again, from the beginning of the suite, once the project lead confirms that `development` runs.

## 9. Test deliverables

- This plan.
- The tests, in `Tests/`.
- `Tests/Results/acceptance-summary.md`, written by `bash Tests/run-and-summarise.sh` (it is not committed; paste it into section 15).
- The record of manual checks.
- The QA lead's weekly reports.

## 10. Testing tasks and schedule

| Task | Who | When |
|---|---|---|
| Write acceptance tests for each Agreed requirement | QA | Before its card moves to Ready |
| Run the whole suite and read the summary | QA lead | [every class, and before each review] |
| Do the manual checks | [who] | [before each release] |
| Update this plan | QA lead | When a requirement is added, changed or withdrawn |

## 11. Environment

A team VM set up as the guides in `Documentation/Onboarding` describe, with the project's Python environment and database; for the browser tests, a browser and its driver (`Tests/requirements-browser.txt`). The tests make their own users and data, and never use a real person's account.

## 12. Responsibilities

| Role | Responsible for |
|---|---|
| QA lead | This plan, the acceptance tests, the summary of each run, and showing each release to the client |
| Developers | The unit tests and their notes; fixing what the acceptance tests find |
| Project lead | Deciding when to release, with section 7 as the guide, and telling the QA lead when it is done |
| Client | Accepting or rejecting each requirement |

## 13. Risks

| Risk | What we do about it |
|---|---|
| A test passes for the wrong reason | Every test is written, and seen to fail, before the feature is built |
| The specification and the tests drift apart | A requirement is changed and its tests are changed in the same branch |
| [The QA lead adds the team's own] | |

## 14. Test cases

The identifier joins the requirement and the criterion: TC-007-2 is REQ-007, criterion 2. A test case ending in B is checked in a browser. Manual checks are numbered M-007-1 and so on. This table was made from the tests themselves; when a test is added, add its row.

| Test case | Requirement and criterion | What is checked | The actual test |
|---|---|---|---|
| TC-001-1 | REQ-001, criterion 1 | a visitor who has not signed in gets the map on the home page | `Tests/Map/test_req_001_map_on_home_page.py`: `test_ac1_home_page_shows_the_map_without_signing_in` |
| TC-001-2 | REQ-001, criterion 2 | the centre the map opens on lies inside the Chesapeake region | `Tests/Map/test_req_001_map_on_home_page.py`: `test_ac2_map_opens_on_the_chesapeake_region` |
| TC-001-3 | REQ-001, criterion 3 | moving and zooming happen in the browser, so a person checks them | `Tests/Map/test_req_001_map_on_home_page.py`: `test_ac3_visitor_can_move_and_zoom_the_map` |
| TC-001-4 | REQ-001, criterion 4 | waits for the client | `Tests/Map/test_req_001_map_on_home_page.py`: `test_ac4_area_of_the_map` |
| M-001-3 | REQ-001, criterion 3 | Move and zoom the map (by hand) | `Tests/manual-checks.md`, M-001-3 |
| TC-002-1 | REQ-002, criterion 1 | an approved forum is given to the map, with its location | `Tests/Map/test_req_002_pins_for_approved_forums.py`: `test_ac1_approved_forum_has_a_pin_at_its_location` |
| TC-002-2 | REQ-002, criterion 2 | forums that are pending or denied are not given to the map; AC 2 again, for the address the map script can also read its data from | `Tests/Map/test_req_002_pins_for_approved_forums.py`: `test_ac2_pending_and_denied_forums_have_no_pin`, `test_ac2_pending_and_denied_forums_are_not_in_the_map_data_feed` |
| TC-002-3 | REQ-002, criterion 3 | choosing a pin happens in the browser, so a person checks it | `Tests/Map/test_req_002_pins_for_approved_forums.py`: `test_ac3_choosing_a_pin_shows_what_is_there` |
| M-002-3 | REQ-002, criterion 3 | Choosing a pin shows what is there (by hand) | `Tests/manual-checks.md`, M-002-3 |
| TC-003-1 | REQ-003, criterion 1 | the map page has a legend naming each project type; colours are drawn in the browser, so a person checks them | `Tests/Map/test_req_003_pin_colour_shows_project_type.py`: `test_ac1_a_legend_names_the_project_types`, `test_ac1_each_project_type_has_its_own_pin_colour` |
| TC-003-2 | REQ-003, criterion 2 | the map is told each forum's type, so it can say it in words; what the visitor sees after choosing a pin is checked by a person | `Tests/Map/test_req_003_pin_colour_shows_project_type.py`: `test_ac2_project_type_is_given_to_the_map_in_words`, `test_ac2_type_is_shown_in_words_when_a_pin_is_chosen` |
| TC-003-3 | REQ-003, criterion 3 | imagery is judged by a person (see REQ-046) | `Tests/Map/test_req_003_pin_colour_shows_project_type.py`: `test_ac3_no_negative_imagery_on_pins` |
| TC-003-4 | REQ-003, criterion 4 | waits for the client | `Tests/Map/test_req_003_pin_colour_shows_project_type.py`: `test_ac4_which_tag_decides_the_colour` |
| M-003-1 | REQ-003, criterion 1 | Each project type has its own pin colour (by hand) | `Tests/manual-checks.md`, M-003-1 |
| M-003-2 | REQ-003, criterion 2 | The type is given in words (by hand) | `Tests/manual-checks.md`, M-003-2 |
| TC-004-1 | REQ-004, criterion 1 | the map has the forum's title, description and tags to show; the map also has the contributor of the forum to show | `Tests/Map/test_req_004_description_of_chosen_pin.py`: `test_ac1_pin_carries_title_description_and_tags`, `test_ac1_pin_carries_who_contributed_it` |
| TC-004-2 | REQ-004, criterion 2 | where the description appears is checked by a person | `Tests/Map/test_req_004_description_of_chosen_pin.py`: `test_ac2_description_appears_without_a_new_page` |
| TC-004-3 | REQ-004, criterion 3 | the picture is checked by a person | `Tests/Map/test_req_004_description_of_chosen_pin.py`: `test_ac3_picture_is_shown_small` |
| M-004-2 | REQ-004, criterion 2 | The description appears without a new page (by hand) | `Tests/manual-checks.md`, M-004-2 |
| M-004-3 | REQ-004, criterion 3 | The picture is shown small (by hand) | `Tests/manual-checks.md`, M-004-3 |
| TC-005-1 | REQ-005, criterion 1 | the map can only share a pin if both forums arrive with one location; the shared pin is drawn in the browser, so a person checks it | `Tests/Map/test_req_005_several_forums_at_one_place.py`: `test_ac1_forums_at_one_place_reach_the_map_with_the_same_location`, `test_ac1_forums_at_one_place_share_one_pin` |
| TC-005-2 | REQ-005, criterion 2 | checked by a person | `Tests/Map/test_req_005_several_forums_at_one_place.py`: `test_ac2_shared_pin_shows_the_most_recent_forum` |
| TC-005-3 | REQ-005, criterion 3 | checked by a person | `Tests/Map/test_req_005_several_forums_at_one_place.py`: `test_ac3_view_more_lists_every_forum_most_recent_first` |
| M-005-1 | REQ-005, criterion 1 | Forums at one place share one pin (by hand) | `Tests/manual-checks.md`, M-005-1 |
| M-005-2 | REQ-005, criterion 2 | The shared pin shows the most recent forum (by hand) | `Tests/manual-checks.md`, M-005-2 |
| M-005-3 | REQ-005, criterion 3 | "View more" lists every forum (by hand) | `Tests/manual-checks.md`, M-005-3 |
| TC-006-1 | REQ-006, criterion 1 | the forum's description on the map page links to its full page | `Tests/Map/test_req_006_full_view_of_a_forum.py`: `test_ac1_map_page_links_to_the_full_page` |
| TC-006-2 | REQ-006, criterion 2 | the full page shows the description, the tags and the comments; media and links to resources are checked by a person | `Tests/Map/test_req_006_full_view_of_a_forum.py`: `test_ac2_full_page_shows_description_tags_and_comments`, `test_ac2_full_page_shows_media_and_resource_links` |
| TC-006-3 | REQ-006, criterion 3 | checked by a person (the menu's Home link does not count) | `Tests/Map/test_req_006_full_view_of_a_forum.py`: `test_ac3_full_page_has_a_button_back_to_the_map` |
| TC-006-4 | REQ-006, criterion 4 | checked by a person | `Tests/Map/test_req_006_full_view_of_a_forum.py`: `test_ac4_map_can_fill_the_screen` |
| M-006-2 | REQ-006, criterion 2 | The full page shows media and links to resources (by hand) | `Tests/manual-checks.md`, M-006-2 |
| M-006-3 | REQ-006, criterion 3 | The full page has a button back to the map (by hand) | `Tests/manual-checks.md`, M-006-3 |
| M-006-4 | REQ-006, criterion 4 | The map can fill the screen (by hand) | `Tests/manual-checks.md`, M-006-4 |
| TC-007-1 | REQ-007, criterion 1 | every tag is offered in the filter panel | `Tests/Map/test_req_007_filter_pins_by_tag.py`: `test_ac1_filter_panel_lists_the_tags` |
| TC-007-2 | REQ-007, criterion 2 | with one tag chosen, only forums with that tag match; the pins change straight away, so the form needs no submit button | `Tests/Map/test_req_007_filter_pins_by_tag.py`: `test_ac2_choosing_a_tag_changes_the_pins`, `test_ac2_filter_has_no_submit_button` |
| TC-007-3 | REQ-007, criterion 3 | with two tags chosen, a forum with either tag matches; a forum with two tags is found by each of them | `Tests/Map/test_req_007_filter_pins_by_tag.py`: `test_ac3_forum_appears_when_any_chosen_tag_matches`, `test_ac3_a_forum_can_have_several_tags` |
| TC-007-4 | REQ-007, criterion 4 | the panel has a control that leads back to the unfiltered map | `Tests/Map/test_req_007_filter_pins_by_tag.py`: `test_ac4_one_control_clears_every_filter` |
| TC-008-1 | REQ-008, criterion 1 | the filter panel offers two project types and three statuses; choosing "organisation" leaves only the organisations' forums; choosing "finished" leaves only finished work | `Tests/Map/test_req_008_filter_by_type_and_status.py`: `test_ac1_panel_offers_both_types_and_all_three_statuses`, `test_ac1_filter_by_project_type`, `test_ac1_filter_by_status` |
| TC-008-2 | REQ-008, criterion 2 | tag, type and status together narrow the map to one forum | `Tests/Map/test_req_008_filter_by_type_and_status.py`: `test_ac2_type_and_status_combine_with_the_tag_filter` |
| TC-009-1 | REQ-009, criterion 1 | waits for the client | `Tests/Map/test_req_009_map_starts_empty.py`: `test_ac1_map_starts_empty_until_the_visitor_chooses` |
| TC-010-1 | REQ-010, criterion 1 | the map page has a search box; a word is found in a title and in a description, whatever its capitals; AC 1, with REQ-002: a pending forum is never a search result | `Tests/Map/test_req_010_search_forums.py`: `test_ac1_search_box_is_on_the_map_page`, `test_ac1_search_finds_words_in_the_title_or_description`, `test_ac1_search_does_not_find_forums_waiting_for_approval` |
| TC-010-2 | REQ-010, criterion 2 | the search results page offers sorting by date | `Tests/Map/test_req_010_search_forums.py`: `test_ac2_results_can_be_sorted_by_date` |
| TC-010-3 | REQ-010, criterion 3 | waits for the client | `Tests/Map/test_req_010_search_forums.py`: `test_ac3_priority_of_sorting` |
| TC-011-1 | REQ-011, criterion 1 | the layout is checked by a person | `Tests/Map/test_req_011_instructions_above_the_map.py`: `test_ac1_instructions_span_the_page_above_the_map` |
| TC-011-2 | REQ-011, criterion 2 | the text above the map says how to move it; the text above the map says how to choose a pin; the text above the map says how to filter | `Tests/Map/test_req_011_instructions_above_the_map.py`: `test_ac2_instructions_say_how_to_move_the_map`, `test_ac2_instructions_say_how_to_choose_a_pin`, `test_ac2_instructions_say_how_to_filter` |
| M-011-1 | REQ-011, criterion 1 | The instructions span the page above the map (by hand) | `Tests/manual-checks.md`, M-011-1 |
| TC-012-1 | REQ-012, criterion 1 | the form is not offered to somebody who has not signed in; posting the form without signing in saves nothing; a signed-in contributor gets the form (and 1 more) | `Tests/Contributing/test_req_012_create_a_forum.py`: `test_ac1_visitor_who_is_not_signed_in_is_sent_to_sign_in`, `test_ac1_nothing_is_saved_for_a_visitor_who_is_not_signed_in`, `test_ac1_signed_in_contributor_is_offered_the_form`, `test_ac1_form_is_reached_from_the_account_pages` |
| TC-012-2 | REQ-012, criterion 2 | leaving out the title, the address or the description saves nothing | `Tests/Contributing/test_req_012_create_a_forum.py`: `test_ac2_title_location_and_description_are_required` |
| TC-012-3 | REQ-012, criterion 3 | tags chosen from the site's list are saved with the forum; only tags on the site's list are accepted; links to resources are checked by a person | `Tests/Contributing/test_req_012_create_a_forum.py`: `test_ac3_tags_from_the_sites_list_are_saved`, `test_ac3_a_tag_that_is_not_on_the_list_is_refused`, `test_ac3_links_to_resources_are_accepted` |
| TC-012-4 | REQ-012, criterion 4 | an address Google cannot find gives a message and saves nothing | `Tests/Contributing/test_req_012_create_a_forum.py`: `test_ac4_address_that_cannot_be_found_is_refused` |
| TC-012-5 | REQ-012, criterion 5 | a forum a contributor submits waits for approval; a pending forum is not on the map page | `Tests/Contributing/test_req_012_create_a_forum.py`: `test_ac5_submitted_forum_is_pending`, `test_ac5_submitted_forum_is_not_shown_on_the_map` |
| TC-012-6 | REQ-012, criterion 6 | waits for the client | `Tests/Contributing/test_req_012_create_a_forum.py`: `test_ac6_name_of_the_person_uploading` |
| TC-012-B | REQ-012, in a browser | REQ-012, REQ-021, REQ-022: a contributor fills in the five steps of the form; a; REQ-012, AC 2: with no title typed, Continue stays on the first step | `Tests/Browser/test_browser_journeys.py`: `test_req012_to_req022_forum_goes_from_the_form_to_the_map_page`, `test_req012_ac2_wizard_does_not_move_on_without_a_title` |
| M-012-3 | REQ-012, criterion 3 | Links to resources are accepted (by hand) | `Tests/manual-checks.md`, M-012-3 |
| TC-013-1 | REQ-013, criterion 1 | the form lets the contributor choose a file; a forum submitted with a picture is saved | `Tests/Contributing/test_req_013_attach_media.py`: `test_ac1_form_has_a_place_to_attach_a_file`, `test_ac1_forum_with_a_picture_is_accepted` |
| TC-013-2 | REQ-013, criterion 2 | a program file is refused, and no forum is saved | `Tests/Contributing/test_req_013_attach_media.py`: `test_ac2_file_of_another_kind_is_refused` |
| TC-013-3 | REQ-013, criterion 3 | the forum's full page shows the picture that was attached | `Tests/Contributing/test_req_013_attach_media.py`: `test_ac3_attached_picture_is_shown_on_the_forums_page` |
| TC-013-4 | REQ-013, criterion 4 | waits for the client | `Tests/Contributing/test_req_013_attach_media.py`: `test_ac4_number_and_size_of_files` |
| TC-014-1 | REQ-014, criterion 1 | a forum submitted without the choice is not saved; the form offers "I am part of this work" and "on its behalf" | `Tests/Contributing/test_req_014_connection_to_the_work.py`: `test_ac1_the_choice_is_required`, `test_ac1_the_choice_is_between_taking_part_and_posting_on_behalf` |
| TC-014-2 | REQ-014, criterion 2 | the form asks the contributor to confirm that the people concerned agreed | `Tests/Contributing/test_req_014_connection_to_the_work.py`: `test_ac2_posting_on_behalf_asks_for_confirmation_of_agreement` |
| TC-014-3 | REQ-014, criterion 3 | the forum's page says how its contributor is connected to the work | `Tests/Contributing/test_req_014_connection_to_the_work.py`: `test_ac3_forums_page_shows_which_was_chosen` |
| TC-015-1 | REQ-015, criterion 1 | a forum submitted without the choice is not saved | `Tests/Contributing/test_req_015_public_and_private_forums.py`: `test_ac1_public_or_private_must_be_chosen` |
| TC-015-2 | REQ-015, criterion 2 | a visitor sees a private forum's title on its page; a visitor does not see the comments of a private forum | `Tests/Contributing/test_req_015_public_and_private_forums.py`: `test_ac2_any_visitor_can_see_that_a_private_forum_exists`, `test_ac2_visitor_cannot_see_a_private_forums_comments` |
| TC-015-3 | REQ-015, criterion 3 | a signed-in contributor without access is offered "Request access" | `Tests/Contributing/test_req_015_public_and_private_forums.py`: `test_ac3_contributor_without_access_sees_request_access` |
| TC-015-4 | REQ-015, criterion 4 | the creator, a moderator or an administrator manages access | `Tests/Contributing/test_req_015_public_and_private_forums.py`: `test_ac4_access_can_be_given_and_taken_away` |
| TC-015-5 | REQ-015, criterion 5 | a moderator sees the comments of every forum | `Tests/Contributing/test_req_015_public_and_private_forums.py`: `test_ac5_moderator_sees_a_private_forums_comments` |
| TC-016-1 | REQ-016, criterion 1 | a post without a title or a body is refused | `Tests/Contributing/test_req_016_posts_within_a_forum.py`: `test_ac1_post_requires_a_title_and_a_body` |
| TC-016-2 | REQ-016, criterion 2 | the forum's page lists its posts, newest at the top | `Tests/Contributing/test_req_016_posts_within_a_forum.py`: `test_ac2_posts_are_listed_most_recent_first` |
| TC-016-3 | REQ-016, criterion 3 | any signed-in contributor on a public forum; only those with access on a private one | `Tests/Contributing/test_req_016_posts_within_a_forum.py`: `test_ac3_who_may_post` |
| TC-017-1 | REQ-017, criterion 1 | a signed-in contributor's comment is saved on the forum; an empty comment is not saved; AC 1, with REQ-027: commenting needs a signed-in contributor | `Tests/Contributing/test_req_017_comments_and_replies.py`: `test_ac1_comment_with_a_body_is_saved`, `test_ac1_comment_without_a_body_is_refused`, `test_ac1_visitor_who_is_not_signed_in_cannot_comment` |
| TC-017-2 | REQ-017, criterion 2 | a reply is linked to the comment it answers; on the page, the reply follows its comment | `Tests/Contributing/test_req_017_comments_and_replies.py`: `test_ac2_reply_records_the_comment_it_answers`, `test_ac2_reply_is_shown_after_the_comment_it_answers` |
| TC-017-3 | REQ-017, criterion 3 | the earlier comment comes first on the page | `Tests/Contributing/test_req_017_comments_and_replies.py`: `test_ac3_comments_are_listed_by_date` |
| TC-017-4 | REQ-017, criterion 4 | waits for the client | `Tests/Contributing/test_req_017_comments_and_replies.py`: `test_ac4_whether_comments_are_wanted` |
| TC-017-B | REQ-017, in a browser | REQ-017, AC 1 and 2: a contributor comments with the page's form, then replies to the comment | `Tests/Browser/test_browser_journeys.py`: `test_req017_comment_and_reply_through_the_page` |
| TC-018-1 | REQ-018, criterion 1 | the forum's page has a "Report" control | `Tests/Contributing/test_req_018_report_a_post.py`: `test_ac1_forums_page_has_a_report_control` |
| TC-018-2 | REQ-018, criterion 2 | a report with a reason is recorded against the forum; a report with no reason is not recorded | `Tests/Contributing/test_req_018_report_a_post.py`: `test_ac2_report_with_a_reason_is_saved`, `test_ac2_report_without_a_reason_is_refused` |
| TC-018-3 | REQ-018, criterion 3 | a moderator's list of reports shows the forum and the reason; only moderators and administrators can read the reports; the list also shows who made the report | `Tests/Contributing/test_req_018_report_a_post.py`: `test_ac3_report_appears_in_the_moderators_list`, `test_ac3_list_of_reports_is_closed_to_ordinary_members`, `test_ac3_list_shows_who_reported_and_when` |
| TC-018-4 | REQ-018, criterion 4 | waits for the client | `Tests/Contributing/test_req_018_report_a_post.py`: `test_ac4_whether_reporting_needs_a_sign_in` |
| TC-018-B | REQ-018, in a browser | REQ-018, AC 1 and 2: the Report control unfolds a form; a reason and its button save the report | `Tests/Browser/test_browser_journeys.py`: `test_req018_report_control_opens_the_form_and_the_report_is_saved` |
| TC-019-1 | REQ-019, criterion 1 | the forum form says "If you think a tag is missing, let us know" | `Tests/Contributing/test_req_019_suggest_a_tag.py`: `test_ac1_form_invites_tag_suggestions` |
| TC-019-2 | REQ-019, criterion 2 | a suggested tag is put in front of the people who manage tags | `Tests/Contributing/test_req_019_suggest_a_tag.py`: `test_ac2_suggestion_reaches_moderators_and_administrators` |
| TC-019-3 | REQ-019, criterion 3 | free-text tags on posts, which can be searched | `Tests/Contributing/test_req_019_suggest_a_tag.py`: `test_ac3_post_accepts_the_contributors_own_tags` |
| TC-019-4 | REQ-019, criterion 4 | waits for the client | `Tests/Contributing/test_req_019_suggest_a_tag.py`: `test_ac4_priority_of_own_tags` |
| TC-020-1 | REQ-020, criterion 1 | a person checks that both codes exist and print cleanly | `Tests/Contributing/test_req_020_qr_codes.py`: `test_ac1_qr_codes_are_available_to_print` |
| TC-020-2 | REQ-020, criterion 2 | a person scans each code with a phone | `Tests/Contributing/test_req_020_qr_codes.py`: `test_ac2_each_code_opens_the_right_page_on_a_phone` |
| M-020-1 | REQ-020, criterion 1 | QR codes are available to print (by hand) | `Tests/manual-checks.md`, M-020-1 |
| M-020-2 | REQ-020, criterion 2 | Each code opens the right page on a phone (by hand) | `Tests/manual-checks.md`, M-020-2 |
| TC-021 | REQ-021, whole requirement | With REQ-024: an ordinary member is turned away from the list | `Tests/Moderation/test_req_021_forums_waiting_for_approval.py`: `test_list_is_closed_to_ordinary_members` |
| TC-021-1 | REQ-021, criterion 1 | the section is labelled "Upload Requests" | `Tests/Moderation/test_req_021_forums_waiting_for_approval.py`: `test_ac1_section_is_labelled_upload_requests` |
| TC-021-2 | REQ-021, criterion 2 | pending forums are listed; approved ones are not; the list is in the order the forums were submitted; each request names its contributor | `Tests/Moderation/test_req_021_forums_waiting_for_approval.py`: `test_ac2_lists_every_pending_forum_and_no_other`, `test_ac2_oldest_request_comes_first`, `test_ac2_each_request_shows_its_contributor` |
| TC-021-3 | REQ-021, criterion 3 | the moderator can read the whole forum before deciding | `Tests/Moderation/test_req_021_forums_waiting_for_approval.py`: `test_ac3_request_can_be_read_in_full` |
| TC-022-1 | REQ-022, criterion 1 | an approved forum is visible; after approval the forum is given to the map; AC 1, with REQ-024: an ordinary member's attempt changes nothing | `Tests/Moderation/test_req_022_approve_a_forum.py`: `test_ac1_approving_makes_the_forum_visible`, `test_ac1_approved_forum_gets_a_pin`, `test_ac1_ordinary_member_cannot_approve` |
| TC-022-2 | REQ-022, criterion 2 | the contributor gets an email saying the forum was approved | `Tests/Moderation/test_req_022_approve_a_forum.py`: `test_ac2_contributor_is_sent_an_email` |
| TC-023-1 | REQ-023, criterion 1 | with no reason given, the forum stays pending | `Tests/Moderation/test_req_023_deny_a_forum.py`: `test_ac1_denying_without_a_reason_is_refused` |
| TC-023-2 | REQ-023, criterion 2 | a denied forum is not given to the map | `Tests/Moderation/test_req_023_deny_a_forum.py`: `test_ac2_denied_forum_is_not_shown` |
| TC-023-3 | REQ-023, criterion 3 | the contributor gets an email with the reason for the denial | `Tests/Moderation/test_req_023_deny_a_forum.py`: `test_ac3_contributor_is_sent_an_email_with_the_reason` |
| TC-023-4 | REQ-023, criterion 4 | after a denial the contributor can submit again | `Tests/Moderation/test_req_023_deny_a_forum.py`: `test_ac4_contributor_can_submit_a_new_forum` |
| TC-023-5 | REQ-023, criterion 5 | waits for the client | `Tests/Moderation/test_req_023_deny_a_forum.py`: `test_ac5_appeals` |
| TC-024-1 | REQ-024, criterion 1 | an administrator makes a member a moderator; an administrator makes a moderator an ordinary member again | `Tests/Moderation/test_req_024_moderators.py`: `test_ac1_administrator_can_give_the_moderator_role`, `test_ac1_administrator_can_take_the_moderator_role_away` |
| TC-024-2 | REQ-024, criterion 2 | a moderator can do what REQ-021 to REQ-023 allow; a moderator's attempt to promote a member changes nothing; managing accounts is for administrators only | `Tests/Moderation/test_req_024_moderators.py`: `test_ac2_moderator_can_open_the_list_of_pending_forums`, `test_ac2_moderator_cannot_change_a_members_role`, `test_ac2_moderator_cannot_open_the_list_of_members` |
| TC-025-1 | REQ-025, criterion 1 | the button is labelled "Add a Filter"; adding a tag puts it on the site's list; an ordinary member's attempt adds nothing | `Tests/Moderation/test_req_025_manage_the_list_of_tags.py`: `test_ac1_button_is_labelled_add_a_filter`, `test_ac1_administrator_can_add_a_tag`, `test_ac1_ordinary_member_cannot_add_a_tag` |
| TC-025-2 | REQ-025, criterion 2 | a new tag appears in the forum form at once; a new tag appears in the map's filter panel at once | `Tests/Moderation/test_req_025_manage_the_list_of_tags.py`: `test_ac2_new_tag_is_offered_in_the_forum_form`, `test_ac2_new_tag_is_offered_in_the_maps_filter_panel` |
| TC-025-3 | REQ-025, criterion 3 | waits for the client | `Tests/Moderation/test_req_025_manage_the_list_of_tags.py`: `test_ac3_who_manages_tags` |
| TC-026-1 | REQ-026, criterion 1 | the contributors page has "Contributor Sign Up" under "Do you want to contribute?" | `Tests/Accounts/test_req_026_sign_up_as_a_contributor.py`: `test_ac1_contributors_page_has_the_sign_up_button_and_explanation` |
| TC-026-2 | REQ-026, criterion 2 | the form has a username, a password, an email address and a display name; leaving any one of them out makes no account request; the password is typed twice, and the two must agree | `Tests/Accounts/test_req_026_sign_up_as_a_contributor.py`: `test_ac2_sign_up_asks_for_the_four_details`, `test_ac2_each_detail_is_required`, `test_ac2_passwords_that_differ_make_no_request` |
| TC-026-3 | REQ-026, criterion 3 | signing up sends one email, to the address given, with a link; the address counts as confirmed only after the link is opened | `Tests/Accounts/test_req_026_sign_up_as_a_contributor.py`: `test_ac3_a_link_is_sent_to_the_email_address`, `test_ac3_address_is_unconfirmed_until_the_link_is_opened` |
| TC-026-4 | REQ-026, criterion 4 | after confirming the address the request is still pending, and cannot sign in | `Tests/Accounts/test_req_026_sign_up_as_a_contributor.py`: `test_ac4_request_waits_for_an_administrator` |
| TC-027-1 | REQ-027, criterion 1 | the contributors page has a button labelled "Contributor Login" | `Tests/Accounts/test_req_027_sign_in.py`: `test_ac1_contributors_page_has_the_login_button` |
| TC-027-2 | REQ-027, criterion 2 | the right username and password start a session for the member; a wrong password starts no session; a wrong password and an unknown username get the same message | `Tests/Accounts/test_req_027_sign_in.py`: `test_ac2_correct_details_sign_the_contributor_in`, `test_ac2_wrong_password_does_not_sign_in`, `test_ac2_message_does_not_say_which_detail_was_wrong` |
| TC-027-3 | REQ-027, criterion 3 | the map and the public pages open for a visitor who has not signed in | `Tests/Accounts/test_req_027_sign_in.py`: `test_ac3_public_pages_never_ask_for_a_sign_in` |
| TC-027-B | REQ-027, in a browser | REQ-027, AC 2, with REQ-048, AC 2: type the username, Tab, type the password, Enter | `Tests/Browser/test_browser_journeys.py`: `test_req027_sign_in_with_the_keyboard_alone` |
| TC-028-1 | REQ-028, criterion 1 | the section is labelled "User Requests"; the pending request is in the list | `Tests/Accounts/test_req_028_accept_or_reject_account_requests.py`: `test_ac1_section_is_labelled_user_requests`, `test_ac1_requests_are_listed` |
| TC-028-2 | REQ-028, criterion 2 | the list offers "Accept" and "Reject" | `Tests/Accounts/test_req_028_accept_or_reject_account_requests.py`: `test_ac2_each_request_can_be_accepted_or_rejected` |
| TC-028-3 | REQ-028, criterion 3 | after "Accept" the contributor can sign in; after "Reject" the contributor cannot sign in | `Tests/Accounts/test_req_028_accept_or_reject_account_requests.py`: `test_ac3_accepted_account_can_sign_in`, `test_ac3_rejected_account_cannot_sign_in` |
| TC-028-4 | REQ-028, criterion 4 | waits for the client | `Tests/Accounts/test_req_028_accept_or_reject_account_requests.py`: `test_ac4_whether_public_sign_up_stays` |
| TC-029-1 | REQ-029, criterion 1 | the section is labelled "Current Users"; every member is listed with a type, banned members included | `Tests/Accounts/test_req_029_list_of_members_with_search.py`: `test_ac1_section_is_labelled_current_users`, `test_ac1_lists_every_account_with_its_type` |
| TC-029-2 | REQ-029, criterion 2 | searching for part of an email address leaves only that member | `Tests/Accounts/test_req_029_list_of_members_with_search.py`: `test_ac2_search_box_finds_members_by_email_address` |
| TC-030-1 | REQ-030, criterion 1 | the list of members links to each member's edit page; the button is labelled "Edit" | `Tests/Accounts/test_req_030_edit_a_members_details.py`: `test_ac1_each_member_in_the_list_can_be_edited`, `test_ac1_button_is_labelled_edit` |
| TC-030-2 | REQ-030, criterion 2 | the name, the email address, the profile text and the type can all be changed | `Tests/Accounts/test_req_030_edit_a_members_details.py`: `test_ac2_administrator_can_change_the_details` |
| TC-031-1 | REQ-031, criterion 1 | a person checks that banning asks "are you sure?"; an administrator can set a member's type to banned | `Tests/Accounts/test_req_031_stop_a_member_contributing.py`: `test_ac1_ban_control_asks_for_confirmation`, `test_ac1_administrator_can_ban_a_member` |
| TC-031-2 | REQ-031, criterion 2 | a forum submitted by a banned member is not saved; a comment by a banned member is not saved | `Tests/Accounts/test_req_031_stop_a_member_contributing.py`: `test_ac2_banned_member_cannot_create_a_forum`, `test_ac2_banned_member_cannot_comment` |
| TC-031-3 | REQ-031, criterion 3 | nobody can sign up with a banned member's email address; nobody can sign up with a banned member's username | `Tests/Accounts/test_req_031_stop_a_member_contributing.py`: `test_ac3_banned_email_address_cannot_be_used_again`, `test_ac3_banned_username_cannot_be_used_again` |
| TC-031-4 | REQ-031, criterion 4 | waits for the client | `Tests/Accounts/test_req_031_stop_a_member_contributing.py`: `test_ac4_ban_or_delete` |
| M-031-1 | REQ-031, criterion 1 | Banning asks for confirmation (by hand) | `Tests/manual-checks.md`, M-031-1 |
| TC-032-1 | REQ-032, criterion 1 | waits for the client | `Tests/Accounts/test_req_032_confirm_a_sign_in_by_email.py`: `test_ac1_confirm_a_sign_in_by_email` |
| TC-033-1 | REQ-033, criterion 1 | the page lists contributors, with name and mission statement, to any visitor; a signed-in contributor sees the names and mission statements | `Tests/ContributorsPage/test_req_033_list_of_contributors.py`: `test_ac1_visitor_sees_each_contributors_name_and_mission`, `test_ac1_signed_in_contributor_sees_each_name_and_mission` |
| TC-033-2 | REQ-033, criterion 2 | the list says which contributors are individuals and which are organisations | `Tests/ContributorsPage/test_req_033_list_of_contributors.py`: `test_ac2_individuals_and_organisations_can_be_told_apart` |
| TC-033-3 | REQ-033, criterion 3 | each contributor in the list links to a profile page that opens | `Tests/ContributorsPage/test_req_033_list_of_contributors.py`: `test_ac3_choosing_a_contributor_opens_their_profile` |
| TC-034-1 | REQ-034, criterion 1 | the page has a link for each of the 26 letters | `Tests/ContributorsPage/test_req_034_browse_contributors_by_letter.py`: `test_ac1_whole_alphabet_is_shown` |
| TC-034-2 | REQ-034, criterion 2 | choosing G leaves the contributors whose names begin with G | `Tests/ContributorsPage/test_req_034_browse_contributors_by_letter.py`: `test_ac2_choosing_a_letter_shows_names_that_begin_with_it` |
| TC-034-3 | REQ-034, criterion 3 | checked in a real browser | `Tests/ContributorsPage/test_req_034_browse_contributors_by_letter.py`: `test_ac3_letters_are_not_styled_as_links` |
| TC-034-B | REQ-034, in a browser | REQ-034, AC 3: the letters are not underlined and not the blue of a link; REQ-034, AC 3: a letter looks different while the pointer is over it | `Tests/Browser/test_browser_layout.py`: `test_req034_ac3_letters_are_not_styled_as_links`, `test_req034_ac3_letter_changes_under_the_pointer` |
| TC-035-1 | REQ-035, criterion 1 | the contributors page has a search box; text from the middle of a name finds it, whatever its capitals | `Tests/ContributorsPage/test_req_035_search_contributors.py`: `test_ac1_page_has_a_search_box`, `test_ac1_search_finds_names_containing_the_text` |
| TC-035-2 | REQ-035, criterion 2 | each result shows the name and the mission statement | `Tests/ContributorsPage/test_req_035_search_contributors.py`: `test_ac2_results_show_name_and_mission_statement` |
| TC-036-1 | REQ-036, criterion 1 | sign-up asks for a description covering skills, needs and questions | `Tests/ContributorsPage/test_req_036_contributor_profile.py`: `test_ac1_creating_an_account_prompts_for_a_description` |
| TC-036-2 | REQ-036, criterion 2 | the profile shows the contributor's description; the profile lists the contributor's approved forums, and not pending ones | `Tests/ContributorsPage/test_req_036_contributor_profile.py`: `test_ac2_profile_shows_the_description`, `test_ac2_profile_shows_the_contributors_approved_forums` |
| TC-036-3 | REQ-036, criterion 3 | a visitor sees the contributor's contact email address | `Tests/ContributorsPage/test_req_036_contributor_profile.py`: `test_ac3_profile_shows_a_contact_email_address` |
| TC-036-4 | REQ-036, criterion 4 | waits for the client | `Tests/ContributorsPage/test_req_036_contributor_profile.py`: `test_ac4_agreement_to_show_the_email_address` |
| TC-037-1 | REQ-037, criterion 1 | the page has the headings the client gave; a person compares the text with what the client supplied | `Tests/ContributorsPage/test_req_037_explain_what_a_contributor_is.py`: `test_ac1_page_has_the_clients_two_headings`, `test_ac1_text_is_the_clients` |
| M-037-1 | REQ-037, criterion 1 | The text is the client's (by hand) | `Tests/manual-checks.md`, M-037-1 |
| TC-038 | REQ-038, whole requirement | The About page opens without signing in | `Tests/InformationPages/test_req_038_about_page.py`: `test_page_opens_for_any_visitor` |
| TC-038-1 | REQ-038, criterion 1 | a person compares the mission statement with the client's | `Tests/InformationPages/test_req_038_about_page.py`: `test_ac1_mission_statement_is_the_clients` |
| TC-038-2 | REQ-038, criterion 2 | a person reads the page for the story and the site's contribution | `Tests/InformationPages/test_req_038_about_page.py`: `test_ac2_story_behind_the_site` |
| TC-038-3 | REQ-038, criterion 3 | the page names St. Mary's College of Maryland; the page says the site was made on behalf of Parisa Rinaldi's vision | `Tests/InformationPages/test_req_038_about_page.py`: `test_ac3_names_the_college`, `test_ac3_names_the_person_whose_vision_it_is` |
| TC-038-4 | REQ-038, criterion 4 | a person reads the page for the values and the audience | `Tests/InformationPages/test_req_038_about_page.py`: `test_ac4_values_and_whom_the_site_serves` |
| TC-038-5 | REQ-038, criterion 5 | one section is about the research team; one section is about the capstone classes, and has a photograph with a description | `Tests/InformationPages/test_req_038_about_page.py`: `test_ac5_has_a_section_for_the_research_team`, `test_ac5_has_a_section_for_the_capstone_classes_with_a_photograph` |
| M-038-1 | REQ-038, criterion 1 | The mission statement is the client's (by hand) | `Tests/manual-checks.md`, M-038-1 |
| M-038-2 | REQ-038, criterion 2 | The story behind the site (by hand) | `Tests/manual-checks.md`, M-038-2 |
| M-038-4 | REQ-038, criterion 4 | Values and audience (by hand) | `Tests/manual-checks.md`, M-038-4 |
| TC-039-1 | REQ-039, criterion 1 | the help page has a list of questions (at least three); checked in a real browser | `Tests/InformationPages/test_req_039_frequently_asked_questions.py`: `test_ac1_help_page_lists_questions`, `test_ac1_choosing_a_question_opens_its_answer` |
| TC-039-2 | REQ-039, criterion 2 | a person checks the list against what the client agreed | `Tests/InformationPages/test_req_039_frequently_asked_questions.py`: `test_ac2_questions_and_answers_are_agreed_with_the_client` |
| TC-039-B | REQ-039, in a browser | REQ-039, AC 1: before a question is chosen, its answer takes no room on the page; REQ-039, AC 1: each question opens its answer when chosen, and closes it when chosen again; REQ-039, AC 1, with REQ-048, AC 2: Enter opens the answer of the question that has the focus | `Tests/Browser/test_browser_help_page.py`: `test_req039_ac1_every_answer_starts_closed`, `test_req039_ac1_choosing_a_question_opens_and_closes_its_answer`, `test_req039_ac1_a_question_can_be_chosen_with_the_keyboard` |
| M-039-2 | REQ-039, criterion 2 | Questions and answers are agreed with the client (by hand) | `Tests/manual-checks.md`, M-039-2 |
| TC-040-1 | REQ-040, criterion 1 | the help page has a numbered list of at least three steps; the help page talks about zooming, filtering and choosing a pin | `Tests/InformationPages/test_req_040_written_guide_to_the_map.py`: `test_ac1_help_page_gives_numbered_steps`, `test_ac1_help_page_covers_moving_filtering_and_opening` |
| TC-041-1 | REQ-041, criterion 1 | the help page has a video; a person watches the video | `Tests/InformationPages/test_req_041_tutorial_video.py`: `test_ac1_help_page_has_a_video`, `test_ac1_video_shows_adding_to_the_map_with_the_clients_narration` |
| TC-041-2 | REQ-041, criterion 2 | the video has a captions track | `Tests/InformationPages/test_req_041_tutorial_video.py`: `test_ac2_video_has_captions` |
| TC-041-3 | REQ-041, criterion 3 | waits for the client | `Tests/InformationPages/test_req_041_tutorial_video.py`: `test_ac3_which_tutorial` |
| M-041-1 | REQ-041, criterion 1 | The tutorial video (by hand) | `Tests/manual-checks.md`, M-041-1 |
| TC-042-1 | REQ-042, criterion 1 | the form has fields for a name, an email address and a message; the form has a "Send" button | `Tests/InformationPages/test_req_042_contact_form.py`: `test_ac1_form_has_name_email_address_and_message`, `test_ac1_form_has_a_send_button` |
| TC-042-2 | REQ-042, criterion 2 | an administrator can read a message a visitor sent; messages hold names and email addresses, so ordinary members cannot read them; a message with no email address to answer is not saved | `Tests/InformationPages/test_req_042_contact_form.py`: `test_ac2_sent_message_appears_in_the_administrators_list`, `test_ac2_messages_are_closed_to_ordinary_members`, `test_ac2_message_without_an_email_address_is_not_sent` |
| TC-042-3 | REQ-042, criterion 3 | after sending, the visitor gets a page of thanks | `Tests/InformationPages/test_req_042_contact_form.py`: `test_ac3_visitor_is_told_the_message_was_sent` |
| TC-042-4 | REQ-042, criterion 4 | the help page has a "Contact Us" button | `Tests/InformationPages/test_req_042_contact_form.py`: `test_ac4_form_is_reached_from_a_button_on_the_help_page` |
| TC-042-B | REQ-042, in a browser | REQ-042, AC 1 to 4: Contact Us opens the form; filling it in and sending it gives a page of thanks; REQ-042, with REQ-048, AC 2: the Escape key closes the form | `Tests/Browser/test_browser_help_page.py`: `test_req042_contact_form_opens_from_its_button_and_sends`, `test_req042_contact_form_closes_with_the_escape_key` |
| TC-043-1 | REQ-043, criterion 1 | the menu on the home page leads to Home, About, Contributors and Help; the entries are called Home, About, Contributors and Help/Tutorial | `Tests/InformationPages/test_req_043_menu_on_every_page.py`: `test_ac1_menu_leads_to_the_four_pages`, `test_ac1_menu_entries_have_the_agreed_names` |
| TC-043-2 | REQ-043, criterion 2 | every page has the same four menu entries; checked in a real browser | `Tests/InformationPages/test_req_043_menu_on_every_page.py`: `test_ac2_menu_is_on_every_page`, `test_ac2_menu_is_in_the_same_place_on_every_page` |
| TC-043-B | REQ-043, in a browser | REQ-043, AC 2: the menu has the same position, height and entries on every page | `Tests/Browser/test_browser_layout.py`: `test_req043_ac2_menu_is_in_the_same_place_on_every_page` |
| TC-044-1 | REQ-044, criterion 1 | a person checks the home, help and About pages | `Tests/InformationPages/test_req_044_logos.py`: `test_ac1_sites_logo_is_at_the_top_left` |
| TC-044-2 | REQ-044, criterion 2 | the footer of every page has the College's logo, with a description; checked in a real browser | `Tests/InformationPages/test_req_044_logos.py`: `test_ac2_every_page_has_the_colleges_logo_in_its_footer`, `test_ac2_colleges_logo_is_at_the_bottom_right` |
| TC-044-3 | REQ-044, criterion 3 | waits for the client | `Tests/InformationPages/test_req_044_logos.py`: `test_ac3_which_logo` |
| TC-044-B | REQ-044, in a browser | REQ-044, AC 2: the College's logo sits in the right-hand half of the footer | `Tests/Browser/test_browser_layout.py`: `test_req044_ac2_colleges_logo_is_at_the_bottom_right` |
| M-044-1 | REQ-044, criterion 1 | The site's logo is at the top left (by hand) | `Tests/manual-checks.md`, M-044-1 |
| TC-045-1 | REQ-045, criterion 1 | one row per forum, with title, latitude, longitude, identifier, tags, date, author and email | `Tests/ExportingData/test_req_045_export_forum_data.py`: `test_ac1_export_has_one_row_for_each_forum` |
| TC-045-2 | REQ-045, criterion 2 | the export can be limited to forums with a chosen tag | `Tests/ExportingData/test_req_045_export_forum_data.py`: `test_ac2_export_can_be_limited_to_one_tag` |
| TC-046-1 | REQ-046, criterion 1 | a person looks at the pins and the site's images | `Tests/NonFunctional/test_req_046_positive_imagery_and_wording.py`: `test_ac1_no_negative_imagery` |
| TC-046-2 | REQ-046, criterion 2 | a person reads the site's own text | `Tests/NonFunctional/test_req_046_positive_imagery_and_wording.py`: `test_ac2_text_speaks_of_solutions_community_and_innovation` |
| TC-046-3 | REQ-046, criterion 3 | waits for the client | `Tests/NonFunctional/test_req_046_positive_imagery_and_wording.py`: `test_ac3_fostering_a_sense_of_community` |
| M-046-2 | REQ-046, criterion 2 | The site's own text is positive (by hand) | `Tests/manual-checks.md`, M-046-2 |
| TC-047-1 | REQ-047, criterion 1 | waits for the client | `Tests/NonFunctional/test_req_047_simple_for_a_new_user.py`: `test_ac1_simple_for_a_new_user` |
| TC-048-1 | REQ-048, criterion 1 | every page has a "viewport" line, which a narrow layout needs; checked in a real browser | `Tests/NonFunctional/test_req_048_works_on_phones_and_computers.py`: `test_ac1_every_page_tells_phones_to_use_their_own_width`, `test_ac1_every_page_fits_a_width_of_360_pixels` |
| TC-048-2 | REQ-048, criterion 2 | a person uses the site by touch, and with the keyboard alone | `Tests/NonFunctional/test_req_048_works_on_phones_and_computers.py`: `test_ac2_every_function_works_by_touch_and_by_keyboard` |
| TC-048-3 | REQ-048, criterion 3 | a person tries Windows, macOS, Android and iOS | `Tests/NonFunctional/test_req_048_works_on_phones_and_computers.py`: `test_ac3_works_on_the_named_systems` |
| TC-048-B | REQ-048, in a browser | REQ-048, AC 1: on a screen 360 pixels wide, no page is wider than the screen | `Tests/Browser/test_browser_layout.py`: `test_req048_ac1_every_page_fits_a_phone_360_pixels_wide` |
| M-048-2 | REQ-048, criterion 2 | Every function works by touch and by keyboard (by hand) | `Tests/manual-checks.md`, M-048-2 |
| M-048-3 | REQ-048, criterion 3 | The site works on the named systems (by hand) | `Tests/manual-checks.md`, M-048-3 |
| TC-049-1 | REQ-049, criterion 1 | a person tries every page in Chrome, on a computer and on a phone | `Tests/NonFunctional/test_req_049_works_in_google_chrome.py`: `test_ac1_every_page_works_in_chrome` |
| TC-049-2 | REQ-049, criterion 2 | waits for the client | `Tests/NonFunctional/test_req_049_works_in_google_chrome.py`: `test_ac2_other_browsers` |
| TC-049-B | REQ-049, in a browser | REQ-049, AC 1: no public page's scripts write an error to the browser's console; REQ-049, AC 1: nor do the pages a signed-in contributor uses; REQ-049, AC 1: nor do the pages an administrator uses | `Tests/Browser/test_browser_script_errors.py`: `test_req049_ac1_public_pages_have_no_script_errors`, `test_req049_ac1_contributors_pages_have_no_script_errors`, `test_req049_ac1_moderation_pages_have_no_script_errors` |
| M-049-1 | REQ-049, criterion 1 | Every page works in Google Chrome (by hand) | `Tests/manual-checks.md`, M-049-1 |
| TC-050 | REQ-050, whole requirement | A withdrawn requirement has no test. This file keeps its place in the list | `Tests/Withdrawn/test_req_050_standalone_program.py`: `test_withdrawn` |

## 15. Results

From `bash Tests/run-and-summarise.sh`:

Run on 2026-12-27, branch `development`, commit `2ba5d352`.

| Requirement | Tests | Passed | Failed | Error | Not yet built | Built early | Skipped |
|---|---|---|---|---|---|---|---|
| REQ-001 Map of the Chesapeake region on the home page | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| REQ-002 Pins for approved forums | 4 | 3 | 0 | 0 | 0 | 0 | 1 |
| REQ-003 Pin colour shows the project type | 6 | 1 | 0 | 0 | 1 | 0 | 4 |
| REQ-004 Description of the chosen pin | 4 | 1 | 0 | 0 | 1 | 0 | 2 |
| REQ-005 Several forums at one place | 4 | 1 | 0 | 0 | 0 | 0 | 3 |
| REQ-006 Full view of a forum, with its resources | 5 | 1 | 0 | 0 | 1 | 0 | 3 |
| REQ-007 Filter pins by tag | 6 | 4 | 0 | 0 | 2 | 0 | 0 |
| REQ-008 Filter by who is doing the work and its status | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| REQ-009 Map starts empty until the visitor chooses | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-010 Search forums | 5 | 3 | 0 | 0 | 1 | 0 | 1 |
| REQ-011 Instructions above the map | 4 | 0 | 0 | 0 | 3 | 0 | 1 |
| REQ-012 Create a forum | 12 | 10 | 0 | 0 | 0 | 0 | 2 |
| REQ-013 Attach pictures, audio or video | 5 | 2 | 0 | 0 | 2 | 0 | 1 |
| REQ-014 Say how the contributor is connected to the work | 4 | 1 | 0 | 0 | 3 | 0 | 0 |
| REQ-015 Public and private forums | 6 | 3 | 0 | 0 | 3 | 0 | 0 |
| REQ-016 Posts within a forum | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| REQ-017 Comments and replies | 7 | 6 | 0 | 0 | 0 | 0 | 1 |
| REQ-018 Report a post | 7 | 5 | 0 | 0 | 1 | 0 | 1 |
| REQ-019 Suggest a tag, and add your own | 4 | 0 | 0 | 0 | 3 | 0 | 1 |
| REQ-020 Reach the site from a QR code | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| REQ-021 List of forums waiting for approval | 6 | 5 | 0 | 0 | 1 | 0 | 0 |
| REQ-022 Approve a forum | 4 | 3 | 0 | 0 | 1 | 0 | 0 |
| REQ-023 Deny a forum, with a reason | 5 | 2 | 0 | 0 | 2 | 0 | 1 |
| REQ-024 Moderators | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| REQ-025 Manage the list of tags | 6 | 4 | 0 | 0 | 1 | 0 | 1 |
| REQ-026 Sign up as a contributor | 7 | 6 | 0 | 0 | 1 | 0 | 0 |
| REQ-027 Sign in | 5 | 4 | 0 | 0 | 1 | 0 | 0 |
| REQ-028 Accept or reject account requests | 6 | 4 | 0 | 0 | 1 | 0 | 1 |
| REQ-029 One list of members, with search | 3 | 1 | 0 | 0 | 2 | 0 | 0 |
| REQ-030 Edit a member's details | 3 | 2 | 0 | 0 | 1 | 0 | 0 |
| REQ-031 Stop a member contributing | 7 | 3 | 0 | 0 | 2 | 0 | 2 |
| REQ-032 Confirm a sign-in by email | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-033 List of contributors | 4 | 2 | 0 | 0 | 2 | 0 | 0 |
| REQ-034 Browse contributors by letter | 3 | 2 | 0 | 0 | 0 | 0 | 1 |
| REQ-035 Search contributors | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| REQ-036 Contributor profile | 5 | 3 | 0 | 0 | 1 | 0 | 1 |
| REQ-037 Explain what a contributor is | 2 | 0 | 0 | 0 | 1 | 0 | 1 |
| REQ-038 About page | 8 | 4 | 0 | 0 | 1 | 0 | 3 |
| REQ-039 Frequently asked questions | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| REQ-040 Written guide to the map | 2 | 1 | 0 | 0 | 1 | 0 | 0 |
| REQ-041 Tutorial video | 4 | 1 | 0 | 0 | 1 | 0 | 2 |
| REQ-042 Contact form | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| REQ-043 Menu on every page | 4 | 2 | 0 | 0 | 1 | 0 | 1 |
| REQ-044 Logos | 4 | 1 | 0 | 0 | 0 | 0 | 3 |
| REQ-045 Export forum data | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| REQ-046 Positive imagery and wording | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| REQ-047 Simple for a new user | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-048 Works on phones and computers | 4 | 0 | 0 | 0 | 1 | 0 | 3 |
| REQ-049 Works in Google Chrome | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| REQ-050 Standalone program | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| **All** | **217** | **113** | **0** | **0** | **48** | **0** | **56** |

Result: `OK`.

"Not yet built" counts tests for requirements nobody has built yet; they are expected, and do not make the result NOT OK. "Built early" counts tests still marked "not yet built" that now pass: take the mark off.

## 16. Approvals

| Role | Name | Date |
|---|---|---|
| QA lead | | |
| Project lead | | |
| Client | | |

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
