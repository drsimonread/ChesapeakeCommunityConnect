# Use the Requirements Board

**Onboarding stage 7 of 7: Working in the team.** When you finish this guide you will be able to find your team's requirements board, say what each column means, and move, add and close a card.

The requirements board shows how far each requirement has got. It is a "kanban board" in GitHub Projects: a row of columns, with one card for each requirement, which moves from left to right as the requirement moves from an idea to something the client has accepted.

Think of the rail in a restaurant kitchen. Each order is a ticket, and the ticket moves along the rail from "taken" to "cooking" to "ready to serve". Nobody rewrites the order to say how far it has got; they move the ticket. So the specification (`Documentation/Requirements/srs.md`) says what each requirement is, and never says where it stands. The board says where it stands, and nothing else.

Each card is a GitHub issue with the label `requirement`, titled with the requirement's identifier and title (for example `REQ-007 Filter pins by tag`).

If anything does not go as this guide describes, look in **If something goes wrong** at the bottom of this page. **BEWARE:** marks a trap worth reading before you act; see [00 Start here](00-start-here.md).

## Before you start

You need a GitHub account that is a collaborator on this repository ([10 Clone your team repository](10-clone-your-team-repository.md), "Before you start"). Everything in this guide is done in a web browser; nothing is typed on your VM.

Part 1 is done once, by whoever owns the repository. If the board already exists (it will, unless you are setting up a new project), start at Part 2.

## Part 1: Set up the board (once)

### Make the board

1. Sign in to GitHub as the owner of this repository.
2. Click your profile picture, at the top right.
3. Click **Your profile**.
4. Click **Projects**.
5. Click **New project**.
6. Under "Start from scratch", click **Board**.
7. Type the name `Chesapeake Community Connect requirements`.
8. Click **Create project**.

### Make the seven columns

A new board starts with three columns (Todo, In Progress and Done). The columns are the options of a field called "Status".

1. Click the **...** at the top of the Todo column.
2. Click the option that edits the column's details.
3. Change the name to `Draft`, and save.
4. In the same way, rename In Progress to `In progress` and Done to `Accepted`.
5. Click the **+** to the right of the last column.
6. Add a column called `Agreed`.
7. Add three more in the same way: `Ready`, `Built` and `Verified`.
8. Drag the columns by their headings into this order: Draft, Agreed, Ready, In progress, Built, Verified, Accepted.

### Put the requirement cards on it

The cards already exist as issues in this repository; they only need adding to the board.

1. Click **+ Add item** at the bottom of the Draft column.
2. Click the **+** at the left of the box that opens.
3. Click **Add item from repository**.
4. Choose this repository (`ChesapeakeCommunityConnect`).
5. In the search box, type `label:requirement`.
6. Tick the box that selects every issue in the list.
7. Click **Add selected items**.
8. If a card arrives in a "No Status" column, drag it to Draft. (To move them all at once, click the first, hold Shift and click the last, then drag.)

### Make new cards arrive by themselves

1. Click the **...** at the top right of the board.
2. Click **Workflows**.
3. Click **Auto-add to project**.
4. Click **Edit**.
5. Under "Filters", choose this repository.
6. Next to it, type `is:issue label:requirement`.
7. Click **Save and turn on workflow**.
8. In the same list, click **Item added to project**.
9. Click **Edit**, set the status it gives to `Draft`, and save and turn it on.

Notice that this workflow adds only issues made or changed after it is turned on, which is why the existing cards were added by hand above.

### Let the team see it and use it

1. In this repository, click **Projects**.
2. Click **Link a project**, and choose the board.
3. Open the board, click the **...** at the top right, and click **Settings**.
4. Click **Manage access**.
5. Add each member of the team, with the role **Write**, so that they can move cards.

BEWARE: a board belongs to a person or an organisation, not to a repository, so being a collaborator on the repository does not by itself let you move a card. If you can see the board and cannot drag a card, ask your instructor to add you (step 5).

## Part 2: Use the board

### Find the board

1. Open this repository on GitHub.
2. Click **Projects**.
3. Click `Chesapeake Community Connect requirements`.

### Read the columns

| Column | What it means | Who moves the card on, and when |
|---|---|---|
| Draft | Written down, not yet agreed | The QA lead, once the client has agreed it |
| Agreed | The client confirms it says what they mean | The QA lead, once its acceptance tests exist and its issues are raised |
| Ready | Everything needed to build it is there | The team, by choosing it at iteration planning |
| In progress | Chosen for this iteration and being built | Its developers, when all its issues are merged into `development` |
| Built | Its code is merged into `development` | The QA lead, when its acceptance tests pass |
| Verified | Its acceptance tests pass on `development` | The QA lead, when the client has seen it in a release and accepted it |
| Accepted | The client has seen it working, and said so | Nobody: it has arrived |

The QA lead is the team's liaison with the client, so every answer from the client reaches the board through them.

Notice that every card starts in Draft, including the cards for features that already exist. The specification your team has inherited was written from the earlier documents and the code, and no client has yet agreed it. In your first iteration the QA lead takes those requirements to the client and moves each card on as it is confirmed, so do not be surprised to find working features sitting in Draft.

### Move a card

1. Find the requirement's card.
2. Drag it to the next column.
3. Click the card's title to open it.
4. Add a comment saying why it moved (for example "Agreed with the client at the check-in").

A card moves one column at a time, and only forwards. If a requirement has to change after it is Built, do not drag its card back: write a new requirement that replaces it (the [software development flow](../software-development-flow.md), section 4, "Changing a requirement", says how).

### Add a card for a new requirement

1. Write the requirement in `Documentation/Requirements/srs.md`, with the next unused identifier.
2. In this repository, click **Issues**.
3. Click **New issue**.
4. Type the title: the identifier, a space, and the requirement's title (for example `REQ-053 Print a summary`).
5. In the description, paste the requirement's statement.
6. Under **Labels**, choose `requirement`.
7. Click **Create**.
8. Open the board and check that the card is in the Draft column.
9. In the specification, add the card's number to the requirement's **Issues** line and to the index.

### Tie the building work to its card

The issues that build a requirement belong under its card, so that the card shows how much of the work is done.

1. Open the requirement's card.
2. Click **Create sub-issue** to raise a new issue under it, or open the menu beside it and click **Add existing issue** to attach one that exists.
3. Name the requirement (for example `REQ-007`) in the issue's description as well.

BEWARE: an issue can have only one parent. Many of the issues raised from the review of the software already sit under a parent issue for their part of the site; leave those where they are, and list them on the card's "Issues that build it" line instead.

### Withdraw a requirement

1. Move the requirement, with the reason, to the section for withdrawn requirements in the specification. Never delete it or reuse its identifier.
2. Open its card.
3. Click the arrow beside **Close issue**.
4. Click **Close as not planned**.
5. Add a comment giving the reason.

## If something goes wrong

- **You cannot drag a card.** You can see the board but have not been given the Write role on it. Ask your instructor (Part 1, "Let the team see it and use it").
- **A new requirement's card is not on the board.** Check that the issue has the label `requirement`. If it has, click **+ Add item** at the bottom of the Draft column and add it by its number (type `#` and the number).
- **A card is in a "No Status" column.** Drag it to the column it belongs in.
- **The buttons are not where this guide says.** GitHub changes its pages from time to time. Look for the same words nearby, and tell your instructor so that this guide can be put right.

## What to do next

The board shows what has been asked for; the tests show whether it has been done. Write one of each kind: [20 Write a test](20-write-a-test.md).

This guide covers the board. For the requirements themselves, the fuller documents are in `Documentation/Requirements`: [finding, writing and checking requirements with your client](../Requirements/requirements-guidelines.md), and the [SRS guide](../Requirements/srs-guide.md) to the format of the specification.

## Sources

- [Quickstart for Projects (GitHub documentation)](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/quickstart-for-projects)
- [Adding items automatically (GitHub documentation)](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically)

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
