# Software Requirements Specification: ChesapeakeCommunityConnect

This specification gathers the requirements from the three earlier Software Requirements Specifications (Spring 2024, Spring 2025 and Fall 2026) and the notes of meetings with the client (2023 to 2025) into the course's standard SRS format. It renumbers every requirement (REQ-001 onwards); section 8 is a concordance showing where each one came from, and where each numbered item of the old documents went.

BEWARE: every requirement here starts in the Draft column of the requirements board (one is withdrawn, and its card is closed). The old documents do not record what the client agreed or what has been tested, so each requirement needs checking with the client and against the site before it moves on. Passages in square brackets are open questions for the client.

## 1. Introduction

### 1.1 Purpose

ChesapeakeCommunityConnect is a website where people and organisations in the Chesapeake region share the environmental and community work they are doing, shown on a map, so that others can learn from it and join in. Its mission, in the client's words, is "to showcase the resilience of the Chesapeake region through a user-friendly platform, where community members can share information on a spectrum of initiatives". This document says what the website must do. It is written for the client (Parisa Rinaldi), for the team building the site, and for next year's team.

### 1.2 Scope

The software will:

- show approved contributions as pins on a map of the Chesapeake region, filtered by tag, type and status;
- let contributors with accounts describe work at a place, with pictures, audio and video, and discuss it in posts and comments;
- have administrators and moderators approve contributions before they appear;
- list contributors so that visitors can find them;
- explain itself through About, help and contact pages.

The software will not:

- record environmental conflicts or hazards: its subject is solutions (REQ-046);
- publish anything that has not been approved;
- serve the related project in Colombia, which the client treats as separate (meeting of Sept. 18, 2023);
- say how each requirement is built or tested (those belong in the issues, the design document and the test plan).

### 1.3 Definitions

| Term | Meaning |
|---|---|
| Visitor | Anyone browsing the site, signed in or not. The client's notes say "User" |
| Contributor | A visitor with an accepted account. Earlier documents also say "organization" |
| Moderator | A contributor who can approve and deny forums and give access to private forums |
| Administrator | A contributor with control of the site: accounts, roles, tags and everything a moderator can do |
| Forum | A piece of work at a place, shown as a pin on the map. Earlier documents also say "upload", "submission", "project" and "post" |
| Post | An update added to a forum |
| Comment | A remark on a post, or a reply to another comment |
| Tag | A category from the site's list, used to filter the map. Earlier documents also say "filter" and "category" |
| Pending, approved, denied | The three states of a submitted forum |
| Public, private | Whether a forum's posts and comments are open to everyone or only to contributors given access |
| EJ Atlas | The Environmental Justice Atlas, the site the client compared this one to |

### 1.4 References

- [SRS, Fall 2026](../Core%20Documents%20by%20Semester/2026FA%20Documentation/FA26_SRS.md)
- [SRS, Spring 2025](../Core%20Documents%20by%20Semester/2025SP%20Documentation/CCC_SRS.md)
- [SRS, Spring 2024](../Core%20Documents%20by%20Semester/2024SP%20Documentation/SP24_SRS.md)
- [Requirement checklist, Spring 2025](../Core%20Documents%20by%20Semester/2025SP%20Documentation/CCC_Reqirement%20Checklist-Requirement_Progress.md)
- [Traceability matrix, Fall 2026](../Core%20Documents%20by%20Semester/2026FA%20Documentation/CCC_Traceability_Matrix.md), which uses the old SRS's numbering
- The notes in [Meetings with Client](../Meetings%20with%20Client), listed in section 8.2
- The privacy documents in [Documentation/Privacy](../Privacy), which were not used as sources here (section 8.3)

## 2. Overall Description

### 2.1 Product perspective

The site continues work begun by the capstone class of Fall 2023 and carried on each semester since. It is a Django web application. It uses Google Maps to draw the map and to turn addresses into locations, can let contributors sign in with Google, and sends email to confirm addresses, reset passwords and report decisions.

### 2.2 Users

| User class | Who they are | What they need from the software |
|---|---|---|
| Visitor | Members of the community, students, researchers, funders and journalists | To find work by place and by kind, read about it and see who is doing it |
| Contributor | Organisations, community groups and individuals doing the work, and College students posting on their behalf | To describe their work, keep it up to date and be found |
| Moderator | Trusted contributors | To check contributions before they appear |
| Administrator | The client and those she appoints | To manage accounts, roles and tags, and everything a moderator does |

### 2.3 Operating environment

- Developers run the site on their own Google Cloud virtual machines, with Python, Django and MariaDB, the database a live site uses too (the onboarding guides in `Documentation/Onboarding`).
- Visitors need a phone or computer with a current browser (REQ-048, REQ-049) and an internet connection.
- [Open question: where the live site is hosted. The repository holds settings for both Google App Engine and Azure.]

### 2.4 Constraints

- Every page must meet WCAG 2.1 AA; the client was told on Nov. 18, 2025 of the work to comply with the College's Digital Accessibility Plan.
- Nothing is published without approval (REQ-021 to REQ-023).
- The site holds personal data (names, email addresses, places linked to people), so the privacy documents in `Documentation/Privacy` apply.
- The site is written in Python with Django, and uses Google Maps.
- Keys and passwords are never kept in the repository (onboarding guides 11 and 14).

### 2.5 Assumptions and dependencies

- Google Maps stays available at a cost the project can meet.
- The site can send email; how the live site sends it is not settled.
- For now most contributors are College students; the client hopes to widen this (Oct. 16, 2023).
- The client, or people she appoints, will act as administrators and moderators.

## 3. Requirements Index

Every requirement in sections 4 and 5, with its card on the requirements board. This document does not say how far a requirement has got; its card does ([19 Use the requirements board](../Onboarding/19-use-the-requirements-board.md)). Keep this table in step with the requirements themselves.

| ID | Title | Card |
|---|---|---|
| REQ-001 | Map of the Chesapeake region on the home page | #253 |
| REQ-002 | Pins for approved forums | #254 |
| REQ-003 | Pin colour shows the project type | #255 |
| REQ-004 | Description of the chosen pin | #256 |
| REQ-005 | Several forums at one place | #257 |
| REQ-006 | Full view of a forum, with its resources | #258 |
| REQ-007 | Filter pins by tag | #259 |
| REQ-008 | Filter by who is doing the work and its status | #260 |
| REQ-009 | Map starts empty until the visitor chooses | #261 |
| REQ-010 | Search forums | #262 |
| REQ-011 | Instructions above the map | #263 |
| REQ-012 | Create a forum | #264 |
| REQ-013 | Attach pictures, audio or video | #265 |
| REQ-014 | Say how the contributor is connected to the work | #266 |
| REQ-015 | Public and private forums | #267 |
| REQ-016 | Posts within a forum | #268 |
| REQ-017 | Comments and replies | #269 |
| REQ-018 | Report a post | #270 |
| REQ-019 | Suggest a tag, and add your own | #271 |
| REQ-020 | Reach the site from a QR code | #272 |
| REQ-021 | List of forums waiting for approval | #274 |
| REQ-022 | Approve a forum | #275 |
| REQ-023 | Deny a forum, with a reason | #276 |
| REQ-024 | Moderators | #277 |
| REQ-025 | Manage the list of tags | #278 |
| REQ-026 | Sign up as a contributor | #279 |
| REQ-027 | Sign in | #280 |
| REQ-028 | Accept or reject account requests | #281 |
| REQ-029 | One list of members, with search | #282 |
| REQ-030 | Edit a member's details | #283 |
| REQ-031 | Stop a member contributing | #284 |
| REQ-032 | Confirm a sign-in by email | #285 |
| REQ-033 | List of contributors | #286 |
| REQ-034 | Browse contributors by letter | #287 |
| REQ-035 | Search contributors | #288 |
| REQ-036 | Contributor profile | #289 |
| REQ-037 | Explain what a contributor is | #290 |
| REQ-038 | About page | #291 |
| REQ-039 | Frequently asked questions | #292 |
| REQ-040 | Written guide to the map | #293 |
| REQ-041 | Tutorial video | #294 |
| REQ-042 | Contact form | #295 |
| REQ-043 | Menu on every page | #296 |
| REQ-044 | Logos | #297 |
| REQ-045 | Export forum data | #298 |
| REQ-046 | Positive imagery and wording | #300 |
| REQ-047 | Simple for a new user | #301 |
| REQ-048 | Works on phones and computers | #302 |
| REQ-049 | Works in Google Chrome | #303 |
| REQ-050 | Standalone program | #304 |
| REQ-051 | Change a forum after it is created | #273 |
| REQ-052 | Meets WCAG 2.1 at level AA | #299 |

## 4. Functional Requirements

### 4.1 The map

#### REQ-001: Map of the Chesapeake region on the home page

**Statement:** A visitor sees an interactive map of the Chesapeake region on the home page.

**Reason:** The map is how the site shows where work is being done; the client wants a regional scope, not a world map.

**Acceptance criteria:**

1. The home page shows the map without the visitor signing in.
2. The map opens showing the Chesapeake Bay region.
3. The visitor can move the map and zoom in and out.
4. [Open question for the client: the exact area the map opens on, and whether forums outside it are accepted.]

**Source:** SRS Fall 2026 2.1.1.1, 2.1.1.3; client meeting, Sept. 18, 2023.

**Issues:** Card #253. None yet to build it.

**Tests:** `Tests/Map/test_req_001_map_on_home_page.py`; manual check M-001-3 in `Tests/manual-checks.md`.

#### REQ-002: Pins for approved forums

**Statement:** The map shows a pin at the location of every approved forum.

**Reason:** A pin is the visitor's way in to a piece of work and the place where it is happening.

**Acceptance criteria:**

1. Every approved forum with a location has a pin at that location.
2. A forum that is pending or denied has no pin.
3. Choosing a pin shows what is at that place (REQ-004, REQ-005).

**Source:** SRS Fall 2026 2.1.1.4, 2.2.7.1; client meeting, Sept. 18, 2023.

**Issues:** Card #254. None yet to build it.

**Tests:** `Tests/Map/test_req_002_pins_for_approved_forums.py`; manual check M-002-3 in `Tests/manual-checks.md`.

#### REQ-003: Pin colour shows the project type

**Statement:** Each pin's colour shows its forum's project type.

**Reason:** The client wants a basic marker, colour-coded, so that kinds of work can be told apart at a glance.

**Acceptance criteria:**

1. Each project type has its own pin colour, and a legend beside the map names them.
2. The type is also given in words when a pin is chosen, so that colour is never the only cue.
3. No pin or site image uses negative imagery such as hazard signs (REQ-046).
4. [Open question for the client: a pin can now have several tags (Nov. 18, 2025); which one decides the colour?]

**Source:** SRS Fall 2026 2.1.1.5; client meeting, Sept. 18, 2023; client meeting, Nov. 18, 2025.

**Issues:** Card #255. Built by: #226 (C-4.2).

**Tests:** `Tests/Map/test_req_003_pin_colour_shows_project_type.py`; manual checks M-003-1, M-003-2, M-046-1 in `Tests/manual-checks.md`.

#### REQ-004: Description of the chosen pin

**Statement:** A visitor who chooses a pin sees a short description of its forum beside or below the map.

**Reason:** Visitors should learn what a pin is without leaving the map.

**Acceptance criteria:**

1. Choosing a pin shows the forum's title, who contributed it, its description and its tags.
2. The description appears below the map, or beside it on a wide screen, without a new page loading.
3. Any picture the forum has is shown small with it.

**Source:** SRS Fall 2026 2.1.1.6; client meeting, Oct. 16, 2023; client meeting, March 4, 2024.

**Issues:** Card #256. Built by: #227 (C-4.3).

**Tests:** `Tests/Map/test_req_004_description_of_chosen_pin.py`; manual checks M-004-2, M-004-3 in `Tests/manual-checks.md`.

#### REQ-005: Several forums at one place

**Statement:** A visitor who chooses a place with several forums sees the most recent first and can open the rest.

**Reason:** An organisation may post many times about one farm or site; separate overlapping pins would be a muddle.

**Acceptance criteria:**

1. Forums at the same location share one pin.
2. Choosing it shows the most recent forum, with a "View more" button.
3. "View more" lists every forum at that place, most recent first.

**Source:** SRS Fall 2026 2.1.2.6; team meeting notes, Oct. 4, 2023; client meeting, Oct. 16, 2023.

**Issues:** Card #257. None yet to build it.

**Tests:** `Tests/Map/test_req_005_several_forums_at_one_place.py`; manual checks M-005-1, M-005-2, M-005-3 in `Tests/manual-checks.md`.

#### REQ-006: Full view of a forum, with its resources

**Statement:** A visitor can open a forum's full page from the map, and return to the map from it.

**Reason:** The client did not want pins to jump straight to a full page, but wants the full page and its linked resources one step away, and easy to trace back.

**Acceptance criteria:**

1. The description of a chosen pin has a link to the forum's full page.
2. The full page shows everything about the forum: its description, media, tags, links to resources, posts and comments.
3. The full page has a button that returns to the map.
4. The map itself can be made to fill the screen.

**Source:** SRS Fall 2026 2.1.1.7; client meeting, Sept. 18, 2023; client meeting, March 4, 2024.

**Issues:** Card #258. Built by: #227 (C-4.3).

**Tests:** `Tests/Map/test_req_006_full_view_of_a_forum.py`; manual checks M-006-2, M-006-3, M-006-4 in `Tests/manual-checks.md`.

#### REQ-007: Filter pins by tag

**Statement:** A visitor can choose tags to show only the pins of forums with those tags.

**Reason:** The client wants what EJ Atlas offers (choose a tag, see only that work) with a simpler design.

**Acceptance criteria:**

1. A filter panel lists the tags, to the left of the map on a wide screen.
2. Choosing or clearing a tag changes the pins straight away, with no "Submit" button.
3. A forum can have several tags, and appears when any chosen tag matches.
4. One control clears every filter.

**Source:** SRS Fall 2026 2.1.1.2, 2.2.2.1; client meeting, Sept. 18, 2023; client meeting, Nov. 18, 2025.

**Issues:** Card #259. Built by: #225 (C-4.1), #228 (C-4.5).

**Tests:** `Tests/Map/test_req_007_filter_pins_by_tag.py`.

#### REQ-008: Filter by who is doing the work and its status

**Statement:** A visitor can filter pins by whether the work is an individual's or an organisation's, and by whether it is active, inactive or finished.

**Reason:** Visitors looking for something to join want active work; researchers may want finished work.

**Acceptance criteria:**

1. The filter panel offers the two project types (individual, organisation) and the three statuses (active, inactive, finished).
2. These filters combine with the tag filter (REQ-007).

**Source:** SRS Fall 2026 2.2.2.2; client meeting, Oct. 16, 2023.

**Issues:** Card #260. None yet to build it.

**Tests:** `Tests/Map/test_req_008_filter_by_type_and_status.py`.

#### REQ-009: Map starts empty until the visitor chooses

**Statement:** The map opens with no pins, and the visitor chooses what to see.

**Reason:** The team proposed it so that visitors are not overwhelmed, and the client liked the idea.

**Acceptance criteria:**

1. [Open question for the client: this was agreed on Oct. 16, 2023, but the site opens with every pin shown and later meetings do not mention it. Is it still wanted?]

**Source:** team meeting notes, Oct. 4, 2023; client meeting, Oct. 16, 2023.

**Issues:** Card #261. None yet to build it.

**Tests:** `Tests/Map/test_req_009_map_starts_empty.py`.

#### REQ-010: Search forums

**Statement:** A visitor can search the forums by words in them.

**Reason:** Not everyone looks for work by place.

**Acceptance criteria:**

1. A search box on the map page finds forums whose title or description contains the words typed.
2. The results can be sorted by date created and by date last changed.
3. [Open question for the client: sorting by date was a "should" (not a priority) on Sept. 23, 2024.]

**Source:** client meeting, Nov. 18, 2025; client meeting, Sept. 23, 2024.

**Issues:** Card #262. Built by: #229 (C-4.6).

**Tests:** `Tests/Map/test_req_010_search_forums.py`.

#### REQ-011: Instructions above the map

**Statement:** The map page shows short instructions for using the map, above it.

**Reason:** The client asked for them at the top of the page, across its full width.

**Acceptance criteria:**

1. The instructions sit above the map and span the width of the page.
2. They say how to move the map, choose a pin and filter.

**Source:** client meeting, Nov. 18, 2025.

**Issues:** Card #263. Built by: #34 (C-4.4).

**Tests:** `Tests/Map/test_req_011_instructions_above_the_map.py`; manual check M-011-1 in `Tests/manual-checks.md`.

### 4.2 Contributing: forums, posts and comments

#### REQ-012: Create a forum

**Statement:** A signed-in contributor can submit a forum describing a piece of work at a place.

**Reason:** Contributors telling their own stories is the site's core function.

**Acceptance criteria:**

1. Only a signed-in contributor is offered the form, from their account pages.
2. The form requires a title, a location given as an address, and a description.
3. It accepts links to resources, and tags chosen from the site's list.
4. An address that cannot be found is refused with a message, and nothing is saved.
5. A submitted forum is pending (REQ-021) and is not shown on the site.
6. [Open question for the client: the SRS requires the first and last name of the person uploading; should that come from the account, or be asked for each time?]
7. A forum submitted by a trusted member is approved at once. (Assumed from the site as built; to be confirmed with the client.)

**Source:** SRS Fall 2026 2.2.1.1, 2.2.1.2, 2.2.1.3, 2.2.1.4, 2.2.4.7; client meeting, Sept. 18, 2023; client meeting, March 4, 2024; client meeting, Sept. 23, 2024; criterion 7 found by test, December 2026.

**Issues:** Card #264. Built by: #219 (C-2.8), #244 (tests for C-2.8).

**Tests:** `Tests/Contributing/test_req_012_create_a_forum.py`; manual check M-012-3 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_journeys.py`.

#### REQ-013: Attach pictures, audio or video

**Statement:** A contributor can attach audio or visual files to a forum.

**Reason:** The client wants personal stories told in pictures, sound and video, which EJ Atlas lacks.

**Acceptance criteria:**

1. The form accepts image, audio and video files.
2. A file of another kind is refused with a message.
3. Attached media are shown or played on the forum's full page.
4. [Open question for the client: how many files, and how large? On Nov. 18, 2025 the idea was one photo or video for each upload, with size limits to be discussed.]
5. Each picture needs a description in words from the contributor, which the site gives as the picture's text alternative.

**Source:** SRS Fall 2026 2.2.1.5; client meeting, Sept. 18, 2023; client meeting, Sept. 23, 2024; client meeting, Nov. 18, 2025; criterion 5 found by test, December 2026.

**Issues:** Card #265. Built by: #187 (C-2.3), #249 (tests for C-6.7).

**Tests:** `Tests/Contributing/test_req_013_attach_media.py`.

#### REQ-014: Say how the contributor is connected to the work

**Statement:** A contributor marks each forum to say whether they are the people doing the work or are reporting it on their behalf, with consent.

**Reason:** Students will often post about other people's projects, and readers should know which is which.

**Acceptance criteria:**

1. The form has a required choice between "I am part of this work" and "I am posting on its behalf".
2. Choosing the second requires confirming that the people concerned have agreed.
3. The forum's page shows which was chosen.

**Source:** client meeting, Oct. 16, 2023; client meeting, Sept. 23, 2024.

**Issues:** Card #266. Built by: #216 (C-2.5).

**Tests:** `Tests/Contributing/test_req_014_connection_to_the_work.py`.

#### REQ-015: Public and private forums

**Statement:** A contributor marks each forum public or private; a private forum's posts and comments are seen only by contributors given access.

**Reason:** Some groups want a working space as well as a public face.

**Acceptance criteria:**

1. Every forum is marked public or private when it is created.
2. Any visitor can see that a private forum exists, with its title, description and pin, but not its posts or comments.
3. A signed-in contributor without access sees a "Request access" button, which notifies the forum's creator, the moderators and the administrators.
4. The creator, a moderator or an administrator can give and take away access.
5. Moderators and administrators can see every forum's posts and comments.

**Source:** client meeting, Sept. 23, 2024.

**Issues:** Card #267. Built by: #215 (C-2.4).

**Tests:** `Tests/Contributing/test_req_015_public_and_private_forums.py`.

#### REQ-016: Posts within a forum

**Statement:** A contributor with access to a forum can add posts to it.

**Reason:** Work goes on after it is first described; posts are its updates.

**Acceptance criteria:**

1. A post requires a title and a body, and may have media.
2. Posts are listed on the forum's page, most recent first.
3. On a public forum any signed-in contributor can post; on a private forum only those with access.

**Source:** client meeting, Sept. 23, 2024.

**Issues:** Card #268. Built by: #217 (C-2.6).

**Tests:** `Tests/Contributing/test_req_016_posts_within_a_forum.py`.

#### REQ-017: Comments and replies

**Statement:** A contributor can comment on a post and reply to another comment.

**Reason:** The Fall 2026 SRS and the forum model of Sept. 2024 include discussion.

**Acceptance criteria:**

1. A comment requires a body.
2. A reply shows which comment it answers.
3. Comments can be listed by date.
4. [Open question for the client: on Sept. 18 and Oct. 16, 2023 comments were "not necessary" and a worry without enough oversight; later documents include them. Confirm that comments are wanted, and who moderates them.]

**Source:** SRS Fall 2026 2.2.4.8; client meeting, Sept. 23, 2024; client meeting, Sept. 18, 2023; client meeting, Oct. 16, 2023.

**Issues:** Card #269. None yet to build it.

**Tests:** `Tests/Contributing/test_req_017_comments_and_replies.py`; browser tests in `Tests/Browser/test_browser_journeys.py`.

#### REQ-018: Report a post

**Statement:** A user can report a post, giving a reason.

**Reason:** Moderators cannot read everything; readers are the first to see a problem.

**Acceptance criteria:**

1. Every post has a "Report" control.
2. A report requires a reason.
3. The report appears in a list for moderators and administrators, with the post, the reason, who reported it and when.
4. [Open question for the client: must a user be signed in to report?]
5. Repeated reports from one visitor are limited, in the way contact messages are. (Assumed from the site as built; to be confirmed with the client.)

**Source:** SRS Fall 2026 2.2.4.9; criterion 5 found by test, December 2026.

**Issues:** Card #270. Built by: #222 (C-3.2), #245 (tests for C-3.2).

**Tests:** `Tests/Contributing/test_req_018_report_a_post.py`; browser tests in `Tests/Browser/test_browser_journeys.py`.

#### REQ-019: Suggest a tag, and add your own

**Statement:** A contributor can suggest a new tag for the site's list, and add tags of their own to a post.

**Reason:** The client wants the vocabulary to be open, with the community able to say what is missing.

**Acceptance criteria:**

1. The form invites suggestions: "If you think a tag is missing, let us know".
2. A suggestion reaches the moderators and administrators, who can add it to the list (REQ-025).
3. A post accepts free-text tags of the contributor's own, and posts can be searched by them.
4. [Open question for the client: own tags on posts were a "should" (not a priority) on Sept. 23, 2024.]

**Source:** client meeting, Sept. 18, 2023; client meeting, March 4, 2024; client meeting, Sept. 23, 2024.

**Issues:** Card #271. Built by: #218 (C-2.7).

**Tests:** `Tests/Contributing/test_req_019_suggest_a_tag.py`.

#### REQ-020: Reach the site from a QR code

**Statement:** A person can reach the site, and the page for contributing, by scanning a QR code.

**Reason:** The client plans posters in libraries and at key sites so that more people can find and add to the map.

**Acceptance criteria:**

1. A QR code for the home page and one for the contributor sign-up page are available to print.
2. Each opens the right page on a phone.

**Source:** SRS Fall 2026 2.2.4.6; client meeting, Sept. 18, 2023.

**Issues:** Card #272. None yet to build it.

**Tests:** `Tests/Contributing/test_req_020_qr_codes.py`; manual checks M-020-1, M-020-2 in `Tests/manual-checks.md`.

#### REQ-051: Change a forum after it is created

**Statement:** A contributor can change or delete a forum they created, and a change is reviewed as a new forum is.

**Reason:** The site already lets a contributor edit and delete their forums. Without a review, a forum that has been approved could be changed into anything.

**Acceptance criteria:**

1. The forum's contributor can open a form that holds the forum's present details.
2. No other member can change or delete the forum.
3. A forum changed by an ordinary member is pending again, and is not shown, until a moderator approves it. (Assumed from the site as built; to be confirmed with the client.)
4. The contributor can delete their own forum, after confirming.

**Source:** The site as built; found by test, December 2026. No earlier document asks for it.

**Issues:** Card #273. Built by: #213 (C-2.1), #242 (tests for C-2.1), #214 (C-2.2), #243 (tests for C-2.2).

**Tests:** None yet; asked for in #242, #243.

### 4.3 Moderation

#### REQ-021: List of forums waiting for approval

**Statement:** A moderator or administrator can see the forums waiting for approval.

**Reason:** The client wants everything checked before it is posted.

**Acceptance criteria:**

1. The administration pages have a section labelled "Upload Requests".
2. It lists every pending forum, oldest first, with its title, contributor and date.
3. Each can be opened to read in full before deciding.

**Source:** SRS Fall 2026 2.1.5.3; client meeting, Sept. 18, 2023; client meeting, Sept. 23, 2024.

**Issues:** Card #274. Built by: #231 (C-5.1).

**Tests:** `Tests/Moderation/test_req_021_forums_waiting_for_approval.py`.

#### REQ-022: Approve a forum

**Statement:** A moderator or administrator can approve a pending forum, which publishes it.

**Reason:** Approval is the only way anything reaches the map.

**Acceptance criteria:**

1. Approving a forum makes it visible on the site and gives it a pin.
2. The contributor is sent an email saying that it was approved.

**Source:** SRS Fall 2026 2.2.3.1, 2.2.3.2; client meeting, Sept. 23, 2024.

**Issues:** Card #275. Built by: #221 (C-3.1).

**Tests:** `Tests/Moderation/test_req_022_approve_a_forum.py`; browser tests in `Tests/Browser/test_browser_journeys.py`.

#### REQ-023: Deny a forum, with a reason

**Statement:** A moderator or administrator can deny a pending forum, giving a reason.

**Reason:** With a reason, the contributor can put the problem right and try again.

**Acceptance criteria:**

1. Denying requires a reason.
2. A denied forum is not shown on the site.
3. The contributor is sent an email saying that it was denied, with the reason.
4. The contributor can submit a new forum.
5. [Open question for the client: appeals against a denial were mentioned on Sept. 23, 2024; how should one work?]

**Source:** SRS Fall 2026 2.2.3.3, 2.2.3.4; client meeting, March 4, 2024; client meeting, Sept. 23, 2024.

**Issues:** Card #276. Built by: #221 (C-3.1).

**Tests:** `Tests/Moderation/test_req_023_deny_a_forum.py`.

#### REQ-024: Moderators

**Statement:** An administrator can make a contributor a moderator, who can approve and deny forums and give access to private forums.

**Reason:** Administrators should be able to share the day-to-day checking without sharing control of the site.

**Acceptance criteria:**

1. An administrator can give and take away the moderator role.
2. A moderator can do what REQ-021 to REQ-023 and REQ-015 allow, and cannot manage accounts or roles.

**Source:** client meeting, Sept. 23, 2024.

**Issues:** Card #277. None yet to build it.

**Tests:** `Tests/Moderation/test_req_024_moderators.py`.

#### REQ-025: Manage the list of tags

**Statement:** An administrator can add a tag to the site's list.

**Reason:** The list of kinds of work should grow as the community's work does.

**Acceptance criteria:**

1. The administration pages have a button labelled "Add a Filter".
2. A new tag is offered at once in the forum form and in the map's filter panel.
3. [Open question for the client: may moderators add tags, and can tags be renamed or removed?]

**Source:** SRS Fall 2026 2.1.5.8; client meeting, Sept. 23, 2024.

**Issues:** Card #278. Built by: #231 (C-5.1).

**Tests:** `Tests/Moderation/test_req_025_manage_the_list_of_tags.py`.

### 4.4 Accounts

#### REQ-026: Sign up as a contributor

**Statement:** A visitor can ask for a contributor account.

**Reason:** Only contributors can add to the map, and the client wants them called contributors (not organisations), since individuals do this work too.

**Acceptance criteria:**

1. The contributors page has a button labelled "Contributor Sign Up", with a short explanation headed "Do you want to contribute?".
2. Sign-up asks for a username, a password, an email address and a display name.
3. The email address must be confirmed through a link sent to it.
4. The request then waits for an administrator (REQ-028).

**Source:** SRS Fall 2026 2.1.2.2, 2.2.4.2; client meeting, Oct. 16, 2023.

**Issues:** Card #279. Built by: #231 (C-5.1).

**Tests:** `Tests/Accounts/test_req_026_sign_up_as_a_contributor.py`.

#### REQ-027: Sign in

**Statement:** A contributor can sign in with their username and password.

**Reason:** Contributing, and private forums, depend on knowing who the user is.

**Acceptance criteria:**

1. The contributors page has a button labelled "Contributor Login".
2. Correct details sign the contributor in; wrong details show a message that does not say which was wrong.
3. Reading the map and the public pages never asks a visitor to sign in.

**Source:** SRS Fall 2026 2.1.2.1, 2.2.4.1; team meeting notes, Oct. 4, 2023.

**Issues:** Card #280. Built by: #231 (C-5.1).

**Tests:** `Tests/Accounts/test_req_027_sign_in.py`; browser tests in `Tests/Browser/test_browser_journeys.py`.

#### REQ-028: Accept or reject account requests

**Statement:** An administrator can accept or reject each request for a contributor account.

**Reason:** The client wants to know who is posting before they can.

**Acceptance criteria:**

1. The administration pages have a section labelled "User Requests", listing requests oldest first.
2. Each request has "Accept" and "Reject".
3. An accepted account can sign in and contribute; a rejected one cannot.
4. [Open question for the client: on March 4, 2024 the client wanted verification to be something administrators send out, not a public application. Does public sign-up (REQ-026) stay?]

**Source:** SRS Fall 2026 2.1.5.1, 2.2.5.2, 2.1.5.4; client meeting, March 4, 2024.

**Issues:** Card #281. Built by: #209 (C-1.5), #231 (C-5.1).

**Tests:** `Tests/Accounts/test_req_028_accept_or_reject_account_requests.py`.

#### REQ-029: One list of members, with search

**Statement:** An administrator can see every member in one list, with their membership type, and search it.

**Reason:** The client asked for a single list, with banned members in it, to keep things simple.

**Acceptance criteria:**

1. The administration pages have a section labelled "Current Users", listing every account with its type (including banned).
2. A search box finds members by username or email address.

**Source:** SRS Fall 2026 2.1.5.5, 2.2.3.5; client meeting, Nov. 18, 2025.

**Issues:** Card #282. Built by: #210 (C-1.6), #231 (C-5.1).

**Tests:** `Tests/Accounts/test_req_029_list_of_members_with_search.py`.

#### REQ-030: Edit a member's details

**Statement:** An administrator can change a member's details.

**Reason:** Organisations change their names and contacts, and mistakes need correcting.

**Acceptance criteria:**

1. Each member in the list has an "Edit" button.
2. The administrator can change the name, email address and other profile details, and the membership type.

**Source:** SRS Fall 2026 2.2.5.7.

**Issues:** Card #283. Built by: #231 (C-5.1).

**Tests:** `Tests/Accounts/test_req_030_edit_a_members_details.py`.

#### REQ-031: Stop a member contributing

**Statement:** An administrator can ban a member, which keeps the account but stops it posting.

**Reason:** The client wants to keep accounts, and to stop a removed person simply signing up again.

**Acceptance criteria:**

1. Each member in the list has a control to ban them, which asks for confirmation.
2. A banned member cannot create forums, posts or comments.
3. The banned account's username and email address cannot be used for a new account.
4. [Open question for the client: every SRS says the button is labelled "Delete" and removes the account from the database; the meeting of March 4, 2024 says to keep the account. Which is wanted, and what happens to the member's forums?]
5. A banned member cannot sign in, and a session that is open when the ban is made ends at the member's next request.
6. A banned member is not in the list of contributors, and their profile page is not found.

**Source:** SRS Fall 2026 2.2.5.6, 2.2.3.6; client meeting, March 4, 2024; criteria 5 and 6 found by test, December 2026.

**Issues:** Card #284. Built by: #110 (C-1.1), #239 (tests for C-1.1), #206 (C-1.2), #240 (tests for C-1.2).

**Tests:** `Tests/Accounts/test_req_031_stop_a_member_contributing.py`; manual check M-031-1 in `Tests/manual-checks.md`.

#### REQ-032: Confirm a sign-in by email

**Statement:** A contributor confirms each sign-in through a link sent to their email address.

**Reason:** A future idea from the client, for stronger sign-in.

**Acceptance criteria:**

1. [Open question for the client: recorded on Nov. 18, 2025 as a future hope ("Google Authentication: send an email to the user, click a link to verify"). Is it wanted for every sign-in, and is Google sign-in part of it?]

**Source:** client meeting, Nov. 18, 2025.

**Issues:** Card #285. None yet to build it.

**Tests:** `Tests/Accounts/test_req_032_confirm_a_sign_in_by_email.py`.

### 4.5 The contributors page

#### REQ-033: List of contributors

**Statement:** A visitor can see a list of the registered contributors, each with a name and mission statement.

**Reason:** The list shows who is behind the work, and lets groups find each other.

**Acceptance criteria:**

1. The contributors page lists every accepted contributor with their name and mission statement.
2. Individuals and organisations can be told apart.
3. Choosing a contributor opens their profile (REQ-036).

**Source:** SRS Fall 2026 2.1.2.5, 2.2.4.5; client meeting, Oct. 16, 2023.

**Issues:** Card #286. Built by: #206 (C-1.2), #240 (tests for C-1.2), #208 (C-1.4), #211 (C-1.7).

**Tests:** `Tests/ContributorsPage/test_req_033_list_of_contributors.py`.

#### REQ-034: Browse contributors by letter

**Statement:** A visitor can jump to the contributors whose names begin with a chosen letter.

**Reason:** A long list needs a quick way in.

**Acceptance criteria:**

1. The whole alphabet is shown across the top of the contributors page.
2. Choosing a letter shows the contributors whose names begin with it.
3. The letters are not styled as links (no underline, no blue), and a letter turns a lighter colour while the pointer is over it.

**Source:** SRS Fall 2026 2.1.2.3, 2.2.4.3; client meeting, Nov. 18, 2025.

**Issues:** Card #287. None yet to build it.

**Tests:** `Tests/ContributorsPage/test_req_034_browse_contributors_by_letter.py`; browser tests in `Tests/Browser/test_browser_layout.py`.

#### REQ-035: Search contributors

**Statement:** A visitor can search the contributors by name.

**Reason:** Visitors often arrive knowing who they are looking for.

**Acceptance criteria:**

1. A search box at the top of the contributors page finds contributors whose names contain the text typed.
2. The results show each contributor's name and mission statement.

**Source:** SRS Fall 2026 2.1.2.4, 2.2.4.4.

**Issues:** Card #288. None yet to build it.

**Tests:** `Tests/ContributorsPage/test_req_035_search_contributors.py`.

#### REQ-036: Contributor profile

**Statement:** A contributor has a profile that says who they are, what they can offer, what they need and what they would like to learn.

**Reason:** The client wants students and groups to find each other: "that organisation is asking questions I want to research".

**Acceptance criteria:**

1. Creating an account prompts for a description covering skills, needs and questions.
2. The profile shows the description and the contributor's forums.
3. The profile shows a contact email address to visitors.
4. [Open question for the client: showing email addresses to the public needs each contributor's agreement.]
5. A contributor's email address is shown only when the contributor has agreed to it, and the choice starts as "not shown". (Assumed from the site as built; to be confirmed with the client.)

**Source:** team meeting notes, Oct. 4, 2023; client meeting, March 4, 2024; criterion 5 found by test, December 2026.

**Issues:** Card #289. Built by: #207 (C-1.3), #241 (tests for C-1.3), #211 (C-1.7).

**Tests:** `Tests/ContributorsPage/test_req_036_contributor_profile.py`.

#### REQ-037: Explain what a contributor is

**Statement:** The contributors page explains what a contributor is and why to become one.

**Reason:** Groups will not sign up without knowing what is being asked of them.

**Acceptance criteria:**

1. The page shows the client's text under the headings "What is a contributor?" and "Why should my organization contribute?".

**Source:** contributor page text from the client, Dec. 2025; client meeting, Oct. 16, 2023.

**Issues:** Card #290. Built by: #231 (C-5.1).

**Tests:** `Tests/ContributorsPage/test_req_037_explain_what_a_contributor_is.py`; manual check M-037-1 in `Tests/manual-checks.md`.

### 4.6 Information pages and navigation

#### REQ-038: About page

**Statement:** A visitor can read an About page giving the site's mission, its story, who is involved and whom it serves.

**Reason:** Visitors and possible contributors need to know whose site this is and what it is for.

**Acceptance criteria:**

1. The page shows the mission statement the client supplied.
2. It tells the story behind the site and how it will contribute to the community.
3. It names St. Mary's College of Maryland as the site's creators, on behalf of Parisa Rinaldi's vision.
4. It describes the site's values and whom it serves.
5. It has two sections: one for the research team, and one for the capstone classes with a group photograph.

**Source:** SRS Fall 2026 2.1.4.1, 2.1.4.2, 2.1.4.3, 2.1.4.4; client meeting, Nov. 18, 2025; text for the site, April 10, 2024.

**Issues:** Card #291. Built by: #232 (C-5.2).

**Tests:** `Tests/InformationPages/test_req_038_about_page.py`; manual checks M-038-1, M-038-2, M-038-4 in `Tests/manual-checks.md`.

#### REQ-039: Frequently asked questions

**Statement:** A visitor can read answers to frequently asked questions on the help page.

**Reason:** Common questions should not need an email to the client.

**Acceptance criteria:**

1. The help page lists the questions; choosing one opens its answer.
2. The questions and answers are agreed with the client.

**Source:** SRS Fall 2026 2.1.3.1; client meeting, Nov. 18, 2025.

**Issues:** Card #292. None yet to build it.

**Tests:** `Tests/InformationPages/test_req_039_frequently_asked_questions.py`; manual check M-039-2 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_help_page.py`.

#### REQ-040: Written guide to the map

**Statement:** A visitor can read the steps for using the map on the help page.

**Reason:** Not everyone will watch a video.

**Acceptance criteria:**

1. The help page gives numbered steps for moving the map, filtering and opening a forum.

**Source:** SRS Fall 2026 2.1.3.3.

**Issues:** Card #293. Built by: #34 (C-4.4).

**Tests:** `Tests/InformationPages/test_req_040_written_guide_to_the_map.py`.

#### REQ-041: Tutorial video

**Statement:** A visitor can watch a short tutorial on the help page.

**Reason:** Showing is quicker than telling for a map; the client will record the narration.

**Acceptance criteria:**

1. The help page shows a screen recording of the basic steps of adding something to the map, with the client's narration.
2. It has captions.
3. [Open question for the client: the SRS asks for a GIF animation of filters and pin descriptions; on Nov. 18, 2025 the client asked for a narrated screencast of uploading. Are both wanted?]

**Source:** SRS Fall 2026 2.1.3.2; client meeting, Nov. 18, 2025.

**Issues:** Card #294. Built by: #136 (C-6.5).

**Tests:** `Tests/InformationPages/test_req_041_tutorial_video.py`; manual check M-041-1 in `Tests/manual-checks.md`.

#### REQ-042: Contact form

**Statement:** A visitor can send a message to the administrators through a contact form.

**Reason:** Visitors need a way to reach the people behind the site without an account.

**Acceptance criteria:**

1. The form has fields for a name, an email address and a message, and a "Send" button.
2. A sent message appears in a list for administrators.
3. The visitor is told that the message was sent.
4. The form is reached from a button on the help page.

**Source:** SRS Fall 2026 2.1.6.1, 2.1.6.2, 2.1.6.3, 2.2.8.1, 2.2.8.2, 2.2.8.3, 2.2.8.4; client meeting, Nov. 18, 2025.

**Issues:** Card #295. None yet to build it.

**Tests:** `Tests/InformationPages/test_req_042_contact_form.py`; browser tests in `Tests/Browser/test_browser_help_page.py`.

#### REQ-043: Menu on every page

**Statement:** A visitor can reach the main pages from a menu on every page.

**Reason:** Visitors should never have to go back to the home page to find their way.

**Acceptance criteria:**

1. The menu has Home, About, Contributors and Help/Tutorial.
2. It is on every page, in the same place.

**Source:** SRS Fall 2026 2.2.6.1.

**Issues:** Card #296. Built by: #231 (C-5.1).

**Tests:** `Tests/InformationPages/test_req_043_menu_on_every_page.py`; browser tests in `Tests/Browser/test_browser_layout.py`.

#### REQ-044: Logos

**Statement:** Every page shows the site's logo and the St. Mary's College of Maryland logo.

**Reason:** The logos say whose site it is and who built it.

**Acceptance criteria:**

1. The site's logo is at the top left of the home, help and About pages.
2. The College's logo is at the bottom right of every page.
3. [Open question for the client: which logo is the top-left one (the Spring 2025 checklist asks whether it is the College's)? The College's logo may be used only from its official files.]
4. No page uses the College seal, which the College's brand guide rules out.

**Source:** SRS Fall 2026 2.1.1.8, 2.1.3.4, 2.1.4.5, 2.1.7.1; SRS Spring 2024 2.1.2.6; criterion 4 found by test, December 2026.

**Issues:** Card #297. Built by: #137 (C-5.3), #246 (tests for C-5.3), #233 (C-5.4).

**Tests:** `Tests/InformationPages/test_req_044_logos.py`; manual check M-044-1 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_layout.py`.

### 4.7 Exporting data

#### REQ-045: Export forum data

**Statement:** An administrator can export the forums' details as a file.

**Reason:** The client wants to analyse what has been contributed; she said it was not a priority.

**Acceptance criteria:**

1. The export has one row for each forum, with its title, latitude and longitude, identifier, tags (separated by commas in one column), date posted, author's name and author's email address.
2. The export can be limited to forums with a chosen tag.

**Source:** client meeting, March 4, 2024.

**Issues:** Card #298. Built by: #223 (C-3.3).

**Tests:** `Tests/ExportingData/test_req_045_export_forum_data.py`.

## 5. Non-Functional Requirements

Requirements about how well the software works rather than what it does, in the same format as section 4 and numbered in the same sequence. The earlier SRS documents give no requirements for security, performance, accessibility or reliability; WCAG 2.1 AA is a constraint on every page (section 2.4).

### 5.1 Security

None yet.

### 5.2 Performance

None yet.

### 5.3 Accessibility

#### REQ-052: Meets WCAG 2.1 at level AA

**Statement:** Every page meets the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA.

**Reason:** Section 2.4 makes WCAG 2.1 AA a constraint on every page. These criteria are the parts of it a test can check, and the parts the site is known to miss.

**Acceptance criteria:**

1. Every page says what language it is in.
2. Every page has a "skip to content" link as its first control, one main region and one top-level heading.
3. Every page has a title of its own, which names the page.
4. All text has a contrast of 4.5:1 or better against its background, at every size.
5. An automatic checker (axe-core), run on every page signed out, signed in and as an administrator, reports no failure.
6. Every function can be used with the keyboard alone, and the control that has the focus can always be seen.

**Source:** Section 2.4; WCAG 2.1; open issues A11Y-01 to A11Y-15; an automatic check of every page, December 2026.

**Issues:** Card #299. Built by: #127 (C-6.1), #247 (tests for C-6.1), #129 (C-6.3), #128 (C-6.4), #248 (tests for C-6.4), #235 (C-6.6), #133 (C-6.7), #249 (tests for C-6.7), #141 (C-6.8), #250 (tests for C-6.8), #130 (C-6.9).

**Tests:** None yet; asked for in #247, #248, #250.

### 5.4 Reliability and availability

None yet.

### 5.5 Usability, content and compatibility

#### REQ-046: Positive imagery and wording

**Statement:** The site's own images and wording are positive: about solutions and community, not conflict.

**Reason:** The client's aim is to show solutions, where EJ Atlas shows conflicts.

**Acceptance criteria:**

1. Pins and site images use no negative imagery, such as skeletons or hazard signs.
2. The site's own text speaks of solutions, community and innovation.
3. [Open question for the client: "fostering a sense of community" is marked "ideas pending" in the SRS.]

**Source:** SRS Fall 2026, section 1.1; client meeting, Sept. 18, 2023.

**Issues:** Card #300. None yet to build it.

**Tests:** `Tests/NonFunctional/test_req_046_positive_imagery_and_wording.py`; manual checks M-046-1, M-046-2 in `Tests/manual-checks.md`.

#### REQ-047: Simple for a new user

**Statement:** A new user can filter the map, read a pin and submit a forum without instruction.

**Reason:** The client finds EJ Atlas overwhelming, and hard for an ordinary user to add to.

**Acceptance criteria:**

1. [Open question for the client: "simplicity and ease of access" needs a checkable form. Suggested: a person new to the site can filter the map and open a forum within one minute, and a new contributor can submit a forum within five.]

**Source:** SRS Fall 2026, section 1.2; client meeting, Sept. 18, 2023.

**Issues:** Card #301. None yet to build it.

**Tests:** `Tests/NonFunctional/test_req_047_simple_for_a_new_user.py`.

#### REQ-048: Works on phones and computers

**Statement:** The site works on phones as well as laptop and desktop computers.

**Reason:** People will arrive from QR codes on posters, on their phones.

**Acceptance criteria:**

1. Every page can be used at a width of 360 pixels without scrolling sideways.
2. Every function works by touch, and by keyboard and pointing device.
3. The site works on the versions the SRS names and later: Windows 10, macOS 14, Android 11 and iOS 16.

**Source:** SRS Fall 2026 3.1.1, 3.1.2, 3.1.3, 3.2.1, 3.2.2; client meeting, Sept. 18, 2023.

**Issues:** Card #302. Built by: #138 (C-6.2).

**Tests:** `Tests/NonFunctional/test_req_048_works_on_phones_and_computers.py`; manual checks M-048-2, M-048-3 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_layout.py`.

#### REQ-049: Works in Google Chrome

**Statement:** The site works in the current version of Google Chrome.

**Reason:** The client named Chrome as the browser to support first.

**Acceptance criteria:**

1. Every page works in the current version of Chrome on a computer and on a phone.
2. [Open question for the client: should Safari, Firefox and Edge be supported? iPhones use Safari by default.]

**Source:** SRS Fall 2026 6.1; client meeting, Sept. 18, 2023.

**Issues:** Card #303. None yet to build it.

**Tests:** `Tests/NonFunctional/test_req_049_works_in_google_chrome.py`; manual check M-049-1 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_script_errors.py`.

## 6. External Interfaces

The Fall 2026 SRS says only that "the website shall be able to interact and integrate with external systems or APIs" (2.2.5.1). These are the systems the requirements above depend on.

| System | What the software sends | What it receives |
|---|---|---|
| Google Maps | The area to draw, and addresses to look up | Map images, and the latitude and longitude of an address (REQ-001, REQ-012) |
| An email service | Address confirmations, password resets, and approval and denial notices (REQ-022, REQ-023, REQ-026) | Nothing |
| Google sign-in | A request to identify the user | The user's name and email address |
| The visitor's browser | Pages, map data and media | Form entries and uploaded files |

## 7. Withdrawn Requirements

Requirements the client no longer wants stay in the document, moved here with the reason, so that their identifiers are never reused and anyone reading old issues or commits can still find them.

#### REQ-050: Standalone program

**Statement:** "The program shall run standalone, not interacting with a network in any manner."

**Reason:** Carried in every SRS since Spring 2024, apparently from a template for desktop software.

**Reason it was withdrawn:** It contradicts the rest of the specification: the product is a website, which uses Google Maps and sends email. Section 6 lists the systems it connects to. Withdrawn while gathering the requirements, Dec. 2026; confirm with the client.

**Acceptance criteria:**

1. None.

**Source:** SRS Fall 2026 4.1.

**Issues:** Card #304. None yet to build it.

**Tests:** None (withdrawn); `Tests/Withdrawn/test_req_050_standalone_program.py` keeps its place in the list.

## 8. Concordance

### 8.1 From the earlier SRS documents

The three documents share one numbering, with the differences shown. "Same" means the item has the same number in that version, with at most small differences of wording. The last column gives the status the Spring 2025 checklist recorded, where it recorded one; it has not been checked against the site.

| Fall 2026 SRS | Spring 2025 SRS | Spring 2024 SRS | Title in the old SRS | Now | Status recorded in the Spring 2025 checklist |
|---|---|---|---|---|---|
| 2.1.1.1 | Same | Same | World Map Outline | REQ-001 | Completed |
| 2.1.1.2 | Same | Same | World Map Filter | REQ-007 | Completed |
| 2.1.1.3 | Same | Same | World Map Scope | REQ-001 | Completed |
| 2.1.1.4 | Same | Same | Map Pins | REQ-002 | Completed |
| 2.1.1.5 | Same | Same | Map Pin Color | REQ-003 | Not started: curently only red pins? |
| 2.1.1.6 | Same | Same | Descriptive Info | REQ-004 | Not started |
| 2.1.1.7 | Same | Same | Full Screen Option | REQ-006 | In progress: can full screen map; resouces? |
| 2.1.1.8 | Same | Same | Logo Display | REQ-044 | other: Is this the St. Mary's Logo? |
| 2.1.2.1 | Same | Same | Contributor Login Button | REQ-027 | Completed |
| 2.1.2.2 | Same | Same | Contributor Sign up Button | REQ-026 | In progress: in spanish? |
| 2.1.2.3 | Same | Same | Contributor Search Alphabet Display | REQ-034 | Not started |
| 2.1.2.4 | Same | Same | Contributor Search Bar Display | REQ-035 | Not started |
| 2.1.2.5 | Same | Same | Contributor List | REQ-033 | Not started |
| 2.1.2.6 | Same | 2.1.2.7 | View More Button | REQ-005 | Not started |
| 2.1.3.1 | Same | Same | Frequently Asked Questions | REQ-039 | Completed |
| 2.1.3.2 | Same | Same | Map Animation | REQ-041 | Not started |
| 2.1.3.3 | Same | Same | Tutorial Explaining How to Use Website | REQ-040 | Completed |
| 2.1.3.4 | Same | Same | Logo Display | REQ-044 | None |
| 2.1.4.1 | Same | Same | Mission Statement | REQ-038 | Completed |
| 2.1.4.2 | Same | Same | Outline Company Story | REQ-038 | Completed |
| 2.1.4.3 | Same | Same | Explain who is involved in the project | REQ-038 | Completed |
| 2.1.4.4 | Same | Same | Explain whom you serve | REQ-038 | Completed |
| 2.1.4.5 | Same | Same | Logo Display | REQ-044 | other: Is this the St. Mary's Logo? |
| 2.1.5.1 | Same | Same | Admin Account Requests | REQ-028 | None |
| 2.1.5.2 (printed as 2.2.5.2) | Same | Same | Admin User Request Page | REQ-028 | None |
| 2.1.5.3 | Same | Same | Upload Requests | REQ-021 | None |
| 2.1.5.4 | Same | Same | Pending Users | REQ-028 | None |
| 2.1.5.5 | Same | Same | Current Users | REQ-029 | None |
| 2.1.5.6 (printed as 2.2.5.6) | Same | Not present | Account Deletion | REQ-031 | None |
| 2.1.5.7 (printed as 2.2.5.7) | Same | Not present | Account Edit | REQ-030 | None |
| 2.1.5.8 | Same | Same | Admin Add a Filter | REQ-025 | None |
| 2.1.6.1 | Same | Same | Name Field | REQ-042 | Completed: Under Help/FAQ |
| 2.1.6.2 | Same | Same | Email Field | REQ-042 | Completed |
| 2.1.6.3 | Not present | Not present | Message Field | REQ-042 | Completed |
| 2.1.7.1 | Same | Same | Logo on Every Page | REQ-044 | In progress: currently at the bottom center |
| 2.2.1.1 | Same | Same | Title | REQ-012 | None |
| 2.2.1.2 | Same | Same | Name | REQ-012 | None |
| 2.2.1.3 | Same | Same | Location | REQ-012 | None |
| 2.2.1.4 | Same | Same | Content Description | REQ-012 | None |
| 2.2.1.5 | Same | Same | Audio/Visual Content | REQ-013 | None |
| 2.2.2.1 | Same | Same | Submission Filter | REQ-007 | None |
| 2.2.2.2 | Same | Same | Filter Tab | REQ-008 | None |
| 2.2.3.1 | Same | Same | Upload Approval Process | REQ-022 | None |
| 2.2.3.2 | Same | Same | Upload Approval Process Notification | REQ-022 | None |
| 2.2.3.3 | Same | Same | Upload Rejection Process | REQ-023 | None |
| 2.2.3.4 | Same | Same | Upload Rejection Process Notification | REQ-023 | None |
| 2.2.3.5 | Same | Same | Account Search | REQ-029 | None |
| 2.2.3.6 | Same | Same | Account Deletion | REQ-031 | None |
| 2.2.4.1 | Same | Same | Contributor Login Button | REQ-027 | None |
| 2.2.4.2 | Same | Same | Contributor Sign up Button | REQ-026 | None |
| 2.2.4.3 | Same | Same | Contributor Search Alphabet Display | REQ-034 | None |
| 2.2.4.4 | Same | Same | Contributor Search Bar Display | REQ-035 | None |
| 2.2.4.5 | Same | Same | Contributor List | REQ-033 | None |
| 2.2.4.6 | Same | Same | User Accessibility | REQ-020 | None |
| 2.2.4.7 | Same | Same | User Submissions | REQ-012 | None |
| 2.2.4.8 | Not present | Not present | User comments | REQ-017 | None |
| 2.2.4.9 | Not present | Not present | Report Post | REQ-018 | None |
| 2.2.5.1 | Same | Same | Integration with External Systems | Section 6 (too general to be a requirement: it does not say which systems) | None |
| 2.2.6.1 | Same | Same | Homepage Menu Display | REQ-043 | None |
| 2.2.7.1 | Same | Same | Project Selection | REQ-002 | None |
| 2.2.8.1 | Same | Same | Name Field | REQ-042 | None |
| 2.2.8.2 | Same | Same | Email Field | REQ-042 | None |
| 2.2.8.3 | Not present | Not present | Message Field | REQ-042 | None |
| 2.2.8.4 | Not present | Not present | Send | REQ-042 | None |
| 3.1.1 | Same | Same | Compatibility With Computer Hardware | REQ-048 | None |
| 3.1.2 | Same | Same | Compatibility With Mobile Hardware | REQ-048 | None |
| 3.1.3 | Same | Same | Required Hardware for User Input | REQ-048 | None |
| 3.2.1 | Same | Same | Computer Software Compatibility | REQ-048 | None |
| 3.2.2 | Same | Same | Mobile Software Compatibility | REQ-048 | None |
| 4.1 | Same | Same | Standalone Program | REQ-050 | None |
| 6.1 | Same | Same | Website Delivery | REQ-049 | None |
| Not present | Not present | 2.1.2.6 | Logo Display (on the contributor page) | REQ-044 | None |
| 1.1 Purpose | Same | Same | Positive imagery, positive wording, a sense of community | REQ-046 | None |
| 1.2 Scope | Same | Same | Simplicity and ease of access; care over filtering, submission and pins | REQ-047 | None |
| 1.5 System Overview | Same | Same | What the site is for; mobile and desktop through Chrome | Sections 1.1 and 2; REQ-048, REQ-049 | None |
| 5 Performance | Same | Same | A heading with no requirements | Section 5.2: none yet | None |
| 7 or 8 Miscellaneous | Same | Same | "No miscellaneous information at this time" | Nothing to carry over | None |
| Not present | Not present | 7 Schedule | A schedule image | Not a requirement | None |

### 8.2 From the meetings with the client

The files are in `Documentation/Meetings with Client`.

| Source | File | Requirements that draw on it |
|---|---|---|
| Client meeting, Sept. 18, 2023 | `Documentation/Meetings with Client/2023/9_18_23_Meeting_Revision .md` | REQ-001, REQ-002, REQ-003, REQ-006, REQ-007, REQ-012, REQ-013, REQ-017, REQ-019, REQ-020, REQ-021, REQ-046, REQ-047, REQ-048, REQ-049 |
| Team meeting notes, Oct. 4, 2023 | `2023/10_4_23_Meeting.md` (the team's questions, with notes; `10_11_23_Meeting_Topics.md` is the same questions as sent) | REQ-005, REQ-009, REQ-027, REQ-036 |
| Client meeting, Oct. 16, 2023 | `2023/10_16_23_Notes.md` | REQ-004, REQ-005, REQ-008, REQ-009, REQ-014, REQ-017, REQ-026, REQ-033, REQ-037 |
| Client meeting, March 4, 2024 | `2024/3_4_24 Meeting_with_Parisa.md` | REQ-004, REQ-006, REQ-012, REQ-019, REQ-023, REQ-028, REQ-031, REQ-036, REQ-045 |
| Text for the site, April 10, 2024 | `2024/4_10_24_Text_for_Site.md` | REQ-038 |
| Client meeting, Sept. 23, 2024 | `2024/9_23_24_Answers.md` (the questions are in `9_23_24 Question Guideline.md`) | REQ-010, REQ-012, REQ-013, REQ-014, REQ-015, REQ-016, REQ-017, REQ-019, REQ-021, REQ-022, REQ-023, REQ-024, REQ-025 |
| Client meeting, Nov. 18, 2025 | `2025/11_18_2025_Meeting_with_Parisa.md` | REQ-003, REQ-007, REQ-010, REQ-011, REQ-013, REQ-029, REQ-032, REQ-034, REQ-038, REQ-039, REQ-041, REQ-042 |
| Contributor page text from the client, Dec. 2025 | `2025/Contributor Page Text Dec 2025.md` | REQ-037 |
| Video questions and answers, April 15, 2024 | `2024/4_15_24_Video_Questions_And_Answers.md` | None (a script for a video about the project) |

### 8.3 What was not used

- GitHub issues, and features that are on the site but in no SRS (signing in with Google, resetting a password, bookmarks, notifications, deleting an account, and the privacy, cookie and accessibility pages). They are not in this document; each needs a requirement written for it.
- The privacy documents (`Documentation/Privacy`) and the test plans and logs.

### 8.4 What the old documents disagree about

These are recorded as open questions in the requirements named.

- Whether comments are wanted at all (REQ-017).
- Whether removing a member deletes the account or keeps it (REQ-031).
- Whether anyone may ask for an account, or administrators invite contributors (REQ-028).
- Whether the map opens with every pin or with none (REQ-009).
- How many media files a forum may have (REQ-013).
- Whether the tutorial is a GIF animation or a narrated video (REQ-041).
- The old SRS words several requirements as "double-click"; the buttons here are chosen with one click or tap.

### 8.5 Requirements added from testing

These come from no earlier document. They record what running and reading the site showed it must do, so that each fault has an acceptance criterion and a test. REQ-051 and REQ-052 are new. Criteria were added at the end of REQ-012, REQ-013, REQ-018, REQ-031, REQ-036 and REQ-044.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
