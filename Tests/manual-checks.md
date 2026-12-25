# Manual Checks

Some acceptance criteria describe what a person sees or does in a browser: a pin's colour, a page's layout, a video's narration. A test program cannot judge those, so a person checks them by hand, following the steps here.

Each check has a number such as M-005-2: "M" for manual, then the requirement's number, then the number of the check. A test that needs a manual check is reported as "skipped", with that number, when you run the tests.

## How to do a check

1. Start the site (see `RUN_DEV_SERVER.md`), or open the live site.
2. Find the check below by its number.
3. Follow its steps, in order.
4. Compare what you see with the line beginning "Expect".
5. Write the result (the check's number, the date in the form 2027-02-10, your username, and "pass" or "fail" with a sentence saying what you saw) in a comment on the requirement's issue.

A check that fails is a fault, like a test that fails: raise an issue for it.

Several checks need forums on the map. Before you start, make sure the site has at least three approved forums: two at the same address and one somewhere else, with different project types and at least one tag each.

BEWARE: the map itself is drawn by Google Maps, and appears only when the site has a Google Maps key (see `docs/09a-set-up-your-env-file.md`) and you have agreed, on the page, to load Google Maps.

## The map

### M-001-3: Move and zoom the map (REQ-001)

1. Open the home page.
2. Drag the map to the left.
3. Zoom in once.
4. Zoom out once.

Expect: the map follows the drag, and each zoom changes the scale.

### M-002-3: Choosing a pin shows what is there (REQ-002)

1. Open the home page.
2. Choose a pin that stands alone.

Expect: the forum at that place is described, as M-004-2 sets out.

### M-003-1: Each project type has its own pin colour (REQ-003)

1. Open the home page.
2. Find a pin for an individual's forum and a pin for an organisation's forum.
3. Compare each with the legend beside the map.

Expect: the two pins have different colours, and each matches the legend.

### M-003-2: The type is given in words (REQ-003)

1. Open the home page.
2. Choose a pin.

Expect: the description names the project type in words ("Individual" or "Organization"), so colour is not the only cue.

### M-004-2: The description appears without a new page (REQ-004)

1. Open the home page in a wide window.
2. Choose a pin.
3. Make the window narrow (about the width of a phone).
4. Choose another pin.

Expect: each time, the title, contributor, description and tags appear beside the map (wide) or below it (narrow), and the address in the browser's address bar does not change.

### M-004-3: The picture is shown small (REQ-004)

1. Choose the pin of a forum that has a picture.

Expect: the picture appears with the description, small enough not to push the text off the screen.

### M-005-1: Forums at one place share one pin (REQ-005)

1. Open the home page.
2. Find the address where two forums were created.

Expect: one pin, not two overlapping pins.

### M-005-2: The shared pin shows the most recent forum (REQ-005)

1. Choose the shared pin.

Expect: the description is that of the forum created last, with a "View more" button.

### M-005-3: "View more" lists every forum (REQ-005)

1. Choose the shared pin.
2. Choose "View more".

Expect: every forum at that place is listed, the most recent first.

### M-006-2: The full page shows media and links to resources (REQ-006)

1. Open the full page of a forum that has a picture and a link to a resource.

Expect: the picture is shown (a video or sound file can be played), and the link opens the resource.

### M-006-3: The full page has a button back to the map (REQ-006)

1. Open a forum's full page.
2. Look for a button that returns to the map (the menu's own link does not count).
3. Choose it.

Expect: the map page opens.

### M-006-4: The map can fill the screen (REQ-006)

1. Open the home page.
2. Choose the map's full-screen control.
3. Press the Escape key.

Expect: the map fills the screen, then returns to its place.

### M-011-1: The instructions span the page above the map (REQ-011)

1. Open the home page in a wide window.

Expect: the instructions are above the map and as wide as the page's content.

## Contributing

### M-012-3: Links to resources are accepted (REQ-012)

1. Sign in as a contributor.
2. Open the form for creating a forum.
3. Fill it in, giving two links to resources.
4. Submit it.
5. As a moderator, approve the forum.
6. Open the forum's full page.

Expect: both links are shown, and each opens its resource.

### M-020-1: QR codes are available to print (REQ-020)

1. Find the QR code for the home page and the one for the contributor sign-up page.
2. Print each on paper.

Expect: both exist, and each prints sharply at 3 cm wide or more.

### M-020-2: Each code opens the right page on a phone (REQ-020)

1. Point a phone's camera at the printed code for the home page.
2. Open the link it offers.
3. Do the same with the code for the sign-up page.

Expect: the first opens the home page and the second the sign-up page.

## Accounts

### M-031-1: Banning asks for confirmation (REQ-031)

1. Sign in as an administrator.
2. Open the list of members.
3. Choose the control that bans a test member.
4. Choose "Cancel" when asked.
5. Choose the control again, and confirm.

Expect: the site asks before banning; after "Cancel" the member is unchanged, and after confirming the member is banned.

## The contributors page

### M-034-3: The letters are not styled as links (REQ-034)

1. Open the contributors page.
2. Look at the alphabet across the top.
3. Move the pointer over a letter.

Expect: the letters are not blue and not underlined, and a letter turns a lighter colour while the pointer is over it.

### M-037-1: The text is the client's (REQ-037)

1. Open the contributors page.
2. Compare the text under "What is a contributor?" and "Why should my organization contribute?" with the text the client supplied.

Expect: the same words.

## Information pages

### M-038-1: The mission statement is the client's (REQ-038)

1. Open the About page.
2. Compare the mission statement with the one the client supplied.

Expect: the same words.

### M-038-2: The story behind the site (REQ-038)

1. Read the About page.

Expect: it says why the site was made and how it will contribute to the community.

### M-038-4: Values and audience (REQ-038)

1. Read the About page.

Expect: it describes the site's values and says whom the site serves.

### M-039-1: Each answer opens and closes (REQ-039)

1. Open the help page.
2. Choose the first question.
3. Choose it again.
4. Do the same for every other question, using the keyboard for at least one (Tab to reach it, Enter to choose it).

Expect: choosing a question shows its answer, and choosing it again hides the answer.

### M-039-2: Questions and answers are agreed with the client (REQ-039)

1. Compare the questions and answers on the help page with the list the client agreed.

Expect: the same questions and answers.

### M-041-1: The tutorial video (REQ-041)

1. Open the help page.
2. Play the video from start to finish, with the sound on.

Expect: it shows the basic steps of adding something to the map, and the narration is the client's.

### M-043-2: The menu is in the same place on every page (REQ-043)

1. Open the home page and note where the menu is.
2. Open the About, contributors and help pages, a forum's page and the sign-in page in turn.

Expect: the menu is in the same place, with the same entries in the same order, on each.

### M-044-1: The site's logo is at the top left (REQ-044)

1. Open the home, help and About pages in turn.

Expect: the site's logo is at the top left of each.

### M-044-2: The College's logo is at the bottom right (REQ-044)

1. Open any five pages.
2. Scroll to the foot of each.

Expect: the College's logo is at the bottom right of each.

## Non-functional requirements

### M-046-1: No negative imagery (REQ-046, REQ-003)

1. Look at every pin on the map.
2. Look at every picture and icon on the home, About, contributors and help pages.

Expect: no skeletons, hazard signs or other imagery of harm.

### M-046-2: The site's own text is positive (REQ-046)

1. Read the site's own text (not the contributors') on the home, About, contributors and help pages.

Expect: it speaks of solutions, community and innovation, not of blame or disaster.

### M-048-1: Every page fits a width of 360 pixels (REQ-048)

1. Open the site in Google Chrome.
2. Press F12 to open the developer tools.
3. Choose the "Toggle device toolbar" button (a phone and tablet icon).
4. Set the width to 360.
5. Open each page in turn: home, a forum's page, About, contributors, a profile, help, sign in, sign up, and the form for creating a forum.

Expect: no page needs scrolling sideways, and no text or button is cut off.

### M-048-2: Every function works by touch and by keyboard (REQ-048)

1. On a phone or tablet, filter the map, open a forum, sign in and submit a forum, using touch alone.
2. On a computer, do the same using the keyboard alone (Tab, Shift+Tab, Enter, Space and the arrow keys).

Expect: every step can be completed both ways, and with the keyboard you can always see which control has the focus.

### M-048-3: The site works on the named systems (REQ-048)

1. On each of Windows 10 or later, macOS 14 or later, Android 11 or later and iOS 16 or later, open the home page.
2. Filter the map.
3. Open a forum.
4. Sign in.

Expect: each step works on each system. Record the system and its version with the result.

### M-049-1: Every page works in Google Chrome (REQ-049)

1. In the current version of Chrome on a computer, open every page listed in M-048-1.
2. Do the same in Chrome on a phone.

Expect: every page is drawn correctly and every control works. Record Chrome's version number with the result.

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
