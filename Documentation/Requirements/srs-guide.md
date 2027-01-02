# Writing Requirements with the SRS Template

A "requirement" is a statement of something the software must do, or a quality it must have, agreed with the person it is for. A Software Requirements Specification (SRS) is the collection of a project's requirements in one place. This guide explains how to set up your team's SRS from the [template](srs-template.md), how to write a requirement that a developer can build and a tester can check, and how a requirement changes as the project goes on. Every example comes from a worked example, the specification of an invented system's member accounts and authentication (the [SRS example](srs-example-authentication.md), in this folder), so keep it open as you read.

Think of the SRS as the brief an architect agrees with a client before the builders arrive. "A nice kitchen" is not a brief; "an oven at waist height, because the client uses a wheelchair" is. The first leaves the builders guessing and the client disappointed; the second can be built, inspected and signed off. Our job is to turn what the client says into the second kind of statement.

## Before you start

You need:

- Your team repository cloned on your VM, and the routine for issues, branches and merging ([onboarding guides](../Onboarding/00-start-here.md) 13 to 18).
- The course's [software development flow](../software-development-flow.md), which explains the two tracks (requirements one iteration ahead of development) that this guide fits into.

## Part 1: Set up your team's SRS

Do this part only if your project has no SRS yet. Look in the folder `Documentation/Requirements`: if it holds a file named `srs.md`, your team already has its SRS (both of our projects do), so skip this part and go to Part 2.

A team needs only one SRS, so where there is none, only one person does this part, on an issue of its own.

### Step 1: Raise an issue

1. On GitHub, open your team repository's **Issues** tab and click **New issue**.
2. Give it a title such as "Start the SRS from the template", and click **Submit new issue**.
3. Note its number.

### Step 2: Copy the template into the repository, if there is no `srs.md`

1. In VS Code, connected to your VM, make your branch for the issue from an up-to-date `development` ([guide 17](../Onboarding/17-a-typical-development-session.md), Part 2).
2. In the Explorer, open the folder `Documentation/Requirements`.
3. Look for a file named `srs.md`. If there is one, stop here: close the issue you raised, with a comment saying that the SRS already exists, and go to Part 2.
4. If there is none, copy `srs-template.md`, which is in that folder, and name the copy `srs.md`.

BEWARE: never copy the template over an `srs.md` that exists. The copy would replace every requirement your team has written with an empty form.

The SRS lives in the repository, beside the code, for a reason. Every change to a requirement then has an issue, a branch, an author and a date, recorded by git, which is exactly the history a specification needs; nobody has to email a Word document around and wonder which copy is the latest. That is also why the SRS has no revision history table: `git log Documentation/Requirements/srs.md` is the revision history.

### Step 3: Fill in sections 1 and 2

1. Replace the title's `[Project Name]` with your project's name.
2. Work through sections 1 (Introduction) and 2 (Overall Description), replacing each passage in square brackets.
3. Keep them short: a paragraph or a small table each. Section 1.2 (Scope) is the one worth time, because a clear list of what the system will *not* do settles many arguments before they start.
4. Leave sections 3 to 7 as they are for now.

### Step 4: Commit and merge

1. Commit with a message beginning with the issue number, such as `#45 Start the SRS from the template`.
2. Merge into `development` ([guide 16](../Onboarding/16-merge-your-branch-into-development.md)).

## Part 2: Write a requirement

Each requirement is a short section with the same six labels, in the same order. A fixed shape is dull to write and a pleasure to read: anyone can find the acceptance criteria of any requirement without hunting.

### The parts of a requirement

| Label | What goes there | Example (from REQ-006) |
|---|---|---|
| Heading | The identifier and a short title | `REQ-006: Reset a forgotten password by email` |
| Statement | One sentence saying what the software does, from the user's side | "A member who has forgotten their password can set a new one through a link sent to their confirmed email address." |
| Reason | Why the client wants it | "Without it, a member who forgets their password loses their account..." |
| Acceptance criteria | A numbered list of checkable outcomes | "The email contains a single-use link that expires after 1 hour." |
| Source | Where it came from | Client meeting, Week 5. |
| Issues and Tests | The GitHub issues that build it and the tests that check it, once they exist | #131, #132; `Tests/Accounts/test_req_006_reset_a_forgotten_password_by_email.py` |

### Step 5: Write the statement

1. Start with who: "A visitor can...", "A member can...", or "The system..." for something no user does directly.
2. Say *what* happens, not *how* it is programmed. "A member can log out from any page" is a requirement; "add a `LogoutView` to `urls.py`" is a design decision, and belongs in an issue.
3. Keep it to one sentence and one need. If you find yourself writing "and", ask whether it is two requirements.

Notice that the reason is not decoration. When the client later asks for a change, the reason tells you whether the change still serves it. REQ-012 (log in with email address or username) exists because members forget their usernames, a reason that came from the client at a review; without it written down, the next team would not know why the login page works the way it does.

### Step 6: Write the acceptance criteria

The acceptance criteria are the most important part, because they are what the QA lead turns into tests and what the client checks at the review. A good criterion is something a person could watch happen and say "yes" or "no" to.

| Not checkable | Checkable |
|---|---|
| Passwords must be secure. | A password must be at least 10 characters long. |
| The reset link should expire quickly. | The link expires after 1 hour. |
| Error messages should be helpful. | A username already in use is refused, with a message saying which field is wrong. |
| The page should not leak information. | Whether or not the address belongs to an account, the page says the same thing. |

1. Number the criteria, one outcome each.
2. Use real values: a number of minutes, a button's exact label, the exact message where it matters.
3. Include what happens when things go wrong (a wrong password, an expired link, a cancelled sign-in), not just the happy path. REQ-010 has seven criteria, and most of them are about the cases that are not "everything worked".
4. If you cannot yet say what would count as success, the requirement is still a Draft: write the open question in square brackets as its only criterion, as REQ-009 and REQ-017 do, and take it to the client.

BEWARE: a criterion such as "works correctly" or "is user-friendly" feels finished and tests nothing. If two people could read it and disagree about whether it has been met, rewrite it.

### Step 7: Give it an identifier and file it

1. Look at section 3 (Requirements Index) for the highest identifier used so far, and take the next one: if the last is REQ-017, yours is REQ-018.
2. Put the requirement under the feature it belongs to in section 4 (or section 5, for the non-functional requirements of Part 5), adding a `###` feature heading if none fits.
3. Add a row for it to the index in section 3, with its title.
4. Make its card on the team's board: an issue labelled `requirement`, titled with the identifier and title, in the Draft column (Part 4).

Identifiers run in one sequence across the whole document, in the order requirements are written, so under a feature heading they will often be out of numerical order (in the [SRS example](srs-example-authentication.md), REQ-006 comes before REQ-003 because it belongs with the other password requirements). That is fine; the index lists them in order.

BEWARE: never reuse or renumber an identifier, even for a requirement that has been withdrawn. Issues, commit messages and tests refer to requirements by number, and renumbering silently makes all of them point at the wrong thing.

## Part 3: Know when a requirement is Ready

Developers build only requirements marked Ready, so Ready is a promise: everything a developer needs is there. A requirement is Ready when:

1. it has an identifier, a statement, a reason and numbered acceptance criteria;
2. the client has agreed it;
3. the QA lead has written acceptance tests for it, which fail because nothing is built yet;
4. it is small enough to build in one iteration, or has been split until it is;
5. its GitHub issues exist, and each names the requirement (for example "REQ-010") in its description.

If a requirement is too big for one iteration, split it into smaller requirements that each make sense to the client on its own. REQ-010 (log in with an outside account) and REQ-011 (link and unlink outside accounts) began as one requirement; split, the first could be built and demonstrated while the second was still being agreed.

## Part 4: Move a requirement across the board

The specification does not say where a requirement stands; the team's "kanban board" in GitHub Projects does. Think of the board in a restaurant kitchen: each order is a ticket, and the ticket moves along the rail from "taken" to "cooking" to "ready to serve". Nobody rewrites the order to say how far it has got; they move the ticket. The specification is the order, and the card on the board is the ticket.

Each requirement has one card (an issue labelled `requirement`, titled `REQ-006 Reset a forgotten password by email`), and the issues that build it are its sub-issues.

| Column | Meaning | Who moves the card on, and when |
|---|---|---|
| Draft | Written down, not yet agreed | The QA lead, after checking it with the client |
| Agreed | The client confirms it says what they mean | The QA lead, once the acceptance tests exist and the issues are raised |
| Ready | Everything in Part 3 is true | The team, by choosing it at iteration planning |
| In progress | Chosen for this iteration and being built | Its developers, when all its issues are merged into `development` |
| Built | Its code is merged into `development` | The QA lead, when its tests pass |
| Verified | Its acceptance tests pass on `development` | The QA lead, when the client has seen it in a release and accepted it |
| Accepted | The client has seen it working in a release, and said so | Nobody: it has arrived |

To move a card:

1. Open the team's board in GitHub Projects.
2. Drag the requirement's card to the next column.
3. Add a comment to the card saying why it moved (for example "Agreed with the client at the check-in, Week 5").

Notice that moving a card changes nothing in `srs.md`. Only a change to what the requirement says goes through an issue and a branch.

## Part 5: Write non-functional requirements

Most requirements say what the software does; "non-functional" requirements say how well it does it: how secure, how fast, how accessible, how reliable. They go in section 5, in the same format and the same numbering sequence.

They are easy to write badly, because qualities invite vague words. The same rule applies as for any requirement: each criterion must be checkable. "The system is secure" is not a requirement; REQ-014's "after 5 failed attempts for the same account within 15 minutes, further attempts are refused for 15 minutes" is.

Accessibility deserves a word of its own. WCAG 2.1 AA is a constraint on every page (section 2.4 of the template says so), so you do not need a requirement saying "the site is accessible". Write accessibility requirements for the places where it most often goes wrong, as REQ-018 does for forms.

## Part 6: Change or withdraw a requirement

Requirements change; the rules below make each change visible rather than preventing it.

1. A **Draft** or **Agreed** requirement is simply edited.
2. A **Ready** requirement that changes goes back to **Agreed**: revise its tests and issues before it is chosen again.
3. A **Built**, **Verified** or **Accepted** requirement is never edited in place. Write a new requirement that refers to the old one in its reason ("This replaces REQ-003"), and add a **Replaced by:** line to the old one. REQ-003 and REQ-012 show how.
4. A requirement the client no longer wants is "withdrawn": move it to section 7, add a **Reason it was withdrawn:** line, and close its card on the board. REQ-005 shows how.

Why never edit a built requirement? Because its code, its tests and the issues that built it all describe the old version. Edit it in place, and the record says that the software was built to do something it was never built to do; add a new requirement, and anyone can see what was built, when, and why it changed.

## Part 7: Keep the trail

A requirement is only useful if you can follow it to the code and tests that exist because of it, and back again. Three habits make that possible without anyone maintaining a table by hand:

1. Every issue names its requirement in its description: "Builds REQ-010, criteria 1 to 4."
2. Every commit message starts with the issue number and names the requirement: `#135 REQ-010 Add the Continue with Google button`.
3. Every acceptance test names its requirement and its criterion. The requirement's tests are in one file named for it, `Tests/Accounts/test_req_010_log_in_with_an_outside_account.py`, and each test in the file is named for the criterion it checks: `test_ac6_cancelled_sign_in_returns_to_the_log_in_page` checks criterion 6. (A browser test file covers several requirements, so there the number goes in each test's name: `test_req010_ac1_...`.)

Then `git log --grep "REQ-010"` lists every commit for a requirement, its "Tests" line names the file that checks it, and the summary that `bash Tests/run-and-summarise.sh` writes has a row for each requirement, found from the file names alone. The acceptance test plan (`Documentation/Testing/acceptance-test-plan.md`, section 14) lists every criterion as a test case with the test that checks it: TC-010-6 is REQ-010, criterion 6.

BEWARE: a test file that does not follow the pattern still runs, but the summary reports it under "(no requirement named)", and nobody can tell which requirement it protects.

## If something goes wrong

**The client and the team disagree about what a requirement means.** That is the requirements track working: better now than after it is built. Keep the requirement at Draft, write both readings as an open question in square brackets, and settle it at the next client meeting.

**Nobody can write a test for a criterion.** The criterion is not checkable. Rewrite it with a real value or an observable outcome (Step 6), or ask the client what they would look for to decide whether it works.

**Two requirements contradict each other.** Point it out to the client, who decides which wins. Then change the loser as in Part 6 (edit it if it is not yet built; otherwise replace or withdraw it).

**A requirement keeps growing.** Split it (Part 3). A requirement with more than about eight acceptance criteria is usually two.

**git reports a merge conflict in `srs.md`.** Two people changed the file at once, most often the index table in section 3. Resolve it in the VS Code editor as for any conflict ([guide 15](../Onboarding/15-practise-a-merge-conflict.md), Part 3), keeping both sets of rows, and check that no identifier appears twice. If two people took the same identifier, the one merged second takes the next free number and updates its issues.

**A developer started work on a requirement that is not Ready.** Stop, finish the missing parts of Part 3 (most often the acceptance tests or the client's agreement), and then carry on. Work done early is rarely wasted, but work done to the wrong criteria often is.

## What to do next

Read the [SRS example](srs-example-authentication.md) from end to end with this guide open, then write your team's first three requirements as Drafts, and take them to the client.

## Sources

- [ISO/IEC/IEEE 29148: Systems and software engineering, requirements engineering (ISO)](https://www.iso.org/standard/72089.html)
- Karl Wiegers and Joy Beatty, *Software Requirements*, 3rd edition, Microsoft Press, 2013.

---

*Prepared by Simon Read with help from Claude Opus 5.5, an AI model made by Anthropic.*
