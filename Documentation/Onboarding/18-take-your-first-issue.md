# Take Your First Issue

**Onboarding stage 7 of 7: Working in the team.** When you finish this guide you will have taken a real issue, know how to carry it from the board to a merged branch, and know how to hand it on without fuss if you cannot finish it.

Your onboarding issue (guide 10) was a rehearsal: you raised it, branched for it, committed, merged and closed it. This guide is the same journey with real work in it. Think of a relay race. The baton is the issue: at any moment exactly one runner is carrying it, everybody can see who, and it is passed on, never dropped.

Everything in Parts 1, 2, 4 and 5 is done in a web browser, on GitHub. The full account of how the team plans its work is in the [software development flow](reference-software-development-flow.md).

If anything does not go as this guide describes, look in **If something goes wrong** at the bottom of this page. **BEWARE:** marks a trap worth reading before you act; see [00 Start here](00-start-here.md) for what each marker means.

## Before you start

You need:

- To have finished guides 02 to 17, with your onboarding branch merged and your onboarding issue closed ([16 Merge your branch into development](16-merge-your-branch-into-development.md)).
- To know what the roles are ([01 How the team works](01-how-the-team-works.md)), because this guide tells you when to speak to your project lead or your QA lead.

## Part 1: Find an issue

Issues are normally taken at iteration planning, on the first day of each iteration, with the whole team in the room. If you are joining between planning days, ask your project lead which issue to take.

1. Open your team's repository on GitHub and click **Projects**.
2. Click your team's requirements board.
3. Look at the **In progress** column. These are the requirements the team has chosen to build in this iteration.
4. Click a card to open it, and read its "Issues that build it" line and its sub-issues.
5. Go back to the repository and click **Issues**.
6. Look for an open issue that belongs to one of those requirements and has nobody's picture beside it (nobody is assigned).

For a first issue, choose a small one. These labels help:

| Label | What it means |
|---|---|
| `good first issue` | Somebody thought a newcomer could do this |
| `difficulty: easy`, `difficulty: moderate`, `difficulty: hard` | How hard somebody judged the work to be; for a first issue, look for `difficulty: easy` |
| `HTML`, `CSS`, `JavaScript`, `Python`, `Django`, `git`, `database` | The skill the issue mostly needs |
| `urgent` | It matters more than the others; ask before taking one as your first |
| `non-pressing` | Nobody is waiting for it |
| `bug` | Something that is wrong, as against something that is missing |
| `documentation` | The change is to a document or a guide |
| `conflict` (where your repository has it) | Two issues ask for opposite things; it needs a decision before anybody builds it |

BEWARE: do not take an issue whose requirement is still in the **Draft** or **Agreed** column. Developers build only what is **Ready** or **In progress**: until then the client may not have agreed it, and its tests may not exist, so you would be building on sand.

## Part 2: Take it

1. Open the issue and read all of it, including the comments.
2. Find the requirement it names (for example `REQ-012`) and read that requirement in `Documentation/Requirements/srs.md`, with its acceptance criteria. They are the definition of what you are about to build.
3. Read the tests the issue says must pass.
4. On the issue's page, find **Assignees** on the right, and click **assign yourself**.
5. Agree a rough size for the issue with your project lead: small (about a class), medium (about a week) or large (the whole iteration). Add it to the issue as a comment (for example "Size: medium").

The size is for planning only. It is the team's guess at how much of the iteration the issue will take, so that the plan is realistic. Finishing "on time" is never used in place of how difficult the work actually was: a hard problem that overran may be the stronger contribution.

If anything in the issue or the requirement is unclear, ask on the issue, in a comment, before you write any code. A question asked there is answered once, where the next person will find it.

## Part 3: Build it

This part is the routine you already know.

1. Make a branch for the issue from an up-to-date `development`, named `issue_number-username` ([10 Clone your team repository](10-clone-your-team-repository.md), Step 6).
2. Run the tests for the requirement before you change anything, so that you know which are "not yet built": `bash Tests/run-tests.sh -k Req012`, with your requirement's number ([12 Run the project and its tests](12-run-the-project-and-its-tests.md), Part 3).
3. Work in small steps, with a commit for each, every message starting with the issue's number and naming the requirement (for example `#118 REQ-012 Ignore capital letters in search`).
4. Write or update the unit tests for your code ([20 Write a test](20-write-a-test.md), Part 2).
5. Push at the end of every session, and leave a note on the issue if it is not finished ([17 A typical development session](17-a-typical-development-session.md), Steps 10 to 14).

At each stand-up, say what you finished, what you are doing next and what is blocking you. "Nothing yet, and here is why" is a perfectly good report.

## Part 4: Finish it

An issue is done when everything on this list is true:

- its code is merged into `development`, and `development` still runs and is still secure;
- its unit tests are written or brought up to date;
- the tests pass, and nothing that passed before is broken;
- the specification and these guides are updated if the change affects them.

Then:

1. Merge your branch into `development` ([16 Merge your branch into development](16-merge-your-branch-into-development.md)).
2. Take the "not yet built" mark off each acceptance test your work has made pass ([20 Write a test](20-write-a-test.md), Part 1, Step 6), and commit and merge that too.
3. On the issue, add a comment saying what changed and which requirement it served.
4. Click **Close issue**.
5. If yours was the last open issue for its requirement, open the board, drag the requirement's card from **In progress** to **Built**, and add a comment to the card ([19 Use the requirements board](19-use-the-requirements-board.md)).

## Part 5: If you cannot finish it

Everybody gets stuck, and sometimes the right thing is to pass the work on: you are ill, another course has a deadline, or the problem needs somebody who knows a part of the code that you do not. Handing work on promptly is not a fault. Sitting on an issue you are not working on is the thing that hurts the team.

1. Commit and push whatever you have, finished or not ([17 A typical development session](17-a-typical-development-session.md), Steps 10 and 11).
2. On the issue, add a comment saying where the work stands: what is done, what is left, what you tried that did not work, and the name of your branch. The [issue handover note](../Issues/issue-handover-note-template.md) has the text to paste and fill in, and there is an [example](../Issues/issue-handover-note-example.md).
3. Under **Assignees**, click the gear and untick your name.
4. Tell your project lead.

Whoever takes the issue next makes their own branch, `issue_number-username`, starting from yours, so that both people's commits stay on record. Nothing is announced in class.

Notice what counts as a stall: an issue whose owner has made no commits. Your project lead mentions every stall in their bi-weekly report to your instructor, and sends your instructor a message at once when one has lasted a week; your instructor then steps in. The way to stay out of that report is not to hide: commit small and often, say so at stand-up when you are stuck, and hand the issue on if you must.

## If something goes wrong

**There is no "assign yourself" link.** You are not signed in, or you have not accepted the invitation to collaborate on the repository. Check your [GitHub notifications](https://github.com/notifications) for the invitation.

**Every issue for the In progress requirements is taken.** Ask your QA lead for work. There is always testing to do, and an idle developer joins QA until the next planning day.

**The issue does not name a requirement.** Some older issues do not. Ask on the issue which requirement it serves; if the answer is "none", it may be work the client never asked for, and your QA lead decides whether it goes ahead.

**Two issues ask for opposite things.** They should carry the `conflict` label. Do not pick a side yourself: say so on both issues, and tell your QA lead, who takes it to the client.

**I took an issue and then found it is much bigger than its size.** Say so on the issue and at the next stand-up. The project lead may split it or change the plan; that is their job, and telling them early is yours.

## What to do next

Your issue's requirement has a card on the board, and you have been reading the board without being shown round it properly. That is next: [19 Use the requirements board](19-use-the-requirements-board.md).

## Sources

- [Software development flow](reference-software-development-flow.md), sections 2 and 3

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
