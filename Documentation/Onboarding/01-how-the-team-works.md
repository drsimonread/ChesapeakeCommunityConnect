# How the Team Works

**Onboarding stage 1 of 7: Welcome.** When you finish this guide you will know the shape of the work you are joining: how the semester is divided, who does what, and how a piece of work travels from the client's wish to released software. There is nothing to install and nothing to type.

This is the short version. The full one is the [software development flow](../software-development-flow.md), which you should read once you have finished onboarding and again whenever this guide leaves a question open.

## The problem the routine solves

Writing a full specification before anyone writes code wastes most of a semester, but writing code with no specification produces software nobody asked for. Think of building a house while the clients are still deciding on the upstairs: the builders can lay the foundations and frame the ground floor, provided the architect stays a few rooms ahead of them. So the team runs two tracks side by side: a "requirements track" that stays one step ahead, and a "development track" that builds only what the requirements track has made ready.

## Iterations

The semester is divided into two-week "iterations": short, fixed periods of work that each end with something that runs. Both teams keep the same calendar, and each iteration runs from a Monday to a Monday.

Class time is the team's "core hours": the only time the whole team is in one room. It is for what needs the team (planning, stand-ups, reviews, untangling a merge). Most of your building, testing and writing happens outside class, in your own time.

| When in the iteration | What happens |
|---|---|
| First day | Iteration planning: the team chooses which requirements to build, and each developer takes an issue |
| Every class | Stand-up, 10 minutes: what I finished, what I am doing next, what is blocking me |
| Middle | The requirements for the *next* iteration are agreed with the client |
| Last day | Review: the working software is shown |

Your first iteration is mostly these onboarding guides (if you are new to the project), learning the system you have inherited, and the skill quizzes: six on HTML, CSS, JavaScript, Python, Django and git (see the [training resources](reference-training-resources.md)), and one on how the team works. That seventh quiz is on this guide, guide 14 and guides 16 to 21, so read them with care, whether or not you are new to the project.

## Roles

Every student is a developer. On top of that, each team has two leads, and the roles change hands during the year so that everyone writes requirements and everyone tests.

| Role | What they do |
|---|---|
| QA lead | Is the team's liaison with the client. Writes the requirements and keeps the specification consistent. Keeps the acceptance test plan, writes the acceptance tests before a requirement is built (with the developers' help) and checks it after |
| Project lead | Leads the development work: runs iteration planning, checks that work is progressing, keeps `development` working and makes each release |
| Developer (everyone) | Takes issues, builds them on a branch, merges into `development`, keeps the unit tests for their own code, and helps the QA lead to write the acceptance tests |

"QA" is quality assurance: the people whose job is to find out whether the software does what was asked.

## From a wish to released software

Here is the journey of one piece of work, and the guide that covers each step.

1. The client wants something. The QA lead writes it as a "requirement" in the specification (`Documentation/Requirements/srs.md`), with an identifier such as REQ-014 and numbered "acceptance criteria" that say how we shall know it works.
2. The requirement gets a card on the requirements board, in the Draft column (guide 19).
3. The client agrees it, and the QA lead writes acceptance tests for it, which fail because nothing is built yet (guide 20).
4. The work is divided into GitHub issues. Each issue names its requirement.
5. At iteration planning you take an issue (guide 18).
6. You make a branch named for the issue, build the change with its unit tests, commit and push (guides 13 and 17).
7. You merge your branch into `development` yourself (guide 16). The rule is "You break it, you fix it."
8. The acceptance tests now pass, and the QA lead moves the card on.
9. At a release, the project lead merges `development` into `main`, and the QA lead shows the release to the client.

## The ground rules

- **Every piece of work starts as a GitHub issue.** An "issue" is a task, bug or feature recorded on the repository's **Issues** tab, and GitHub numbers each one (#101, #102 and so on).
- **Branches are named `issue_number-username`.** If `sread` works on issue #101, the branch is `101-sread`. Anyone can tell from a branch's name what it is for and whose it is. Branches are never deleted: they are the record of who did what.
- **Nobody merges through pull requests.** A "pull request" asks someone else to review and approve a merge, and there is nobody available to do that. You merge your own branch into `development`, from the terminal.
- **You break it, you fix it.** If your merge breaks `development`, fixing it is your job. Work is merged provided the software still runs and is still secure.
- **Keys and passwords never go into git.** Both repositories are public. Each of you keeps the project's secrets in a `.env` file on your own VM, which git ignores (guides 11 and 14).
- **Commit and push at the end of every session.** Work that exists only on your VM is invisible to your team and your instructor, and is lost if the VM is.
- **Type git commands in the terminal,** not in VS Code's **Source Control** view. Typed commands show you exactly what git says, and they work the same everywhere. The one exception is merge conflicts, which you resolve in the VS Code editor (guide 15).

## Two kinds of test

| | Acceptance tests | Unit tests |
|---|---|---|
| What they check | That the site does what a requirement says | That one small piece of the code works on its own |
| Where they are | `Tests/`, one file for each requirement | Beside the code, in each app |
| Who keeps them | QA | The developers |
| How to run them | `bash Tests/run-and-summarise.sh` | `bash Tests/run-unit-tests.sh` |

Guide 12 has you run both, and guide 20 has you write one of each.

## When work is done

An issue is "done" when all of these are true:

- its code is merged into `development`, and `development` still runs and is still secure;
- its unit tests are written or brought up to date;
- the tests pass, and nothing that passed before is broken;
- the specification and these guides are updated if the change affects them;
- the issue is closed with a comment saying which requirement it served and what changed.

## When work stalls

Everybody gets stuck. Simon says: say so early; a stall that is mentioned at a stand-up costs a day, and one that is hidden costs an iteration. If you cannot finish an issue, hand it on quietly: take your name off it and add a note saying where the work stands and which branch holds it (guide 18 shows how). Handing work on promptly is not a fault.

## How your work is seen

At the end of each iteration, your instructor assesses what you contributed to it, and starts from the record you have left in the repository: your commits on every branch, whether they have reached `development`, and the issues you opened, closed, were assigned or commented on. You can see that same record whenever you like. In a terminal on your VM, in the top folder of your team's repository, type the following, with your own GitHub username in place of `sread`, and press **Enter** or **Return**:

```
python3 Documentation/Onboarding/check-my-progress.py --login sread
```

It shows the last two weeks, changes nothing, and lists anything that does not follow the team's routine, such as finished work that has not been merged, or a week with fewer than two commits pushed. [21 Check your progress](21-check-your-progress.md) explains how to choose an iteration's dates and how to read the report.

Simon says: run it a day or two before each iteration ends, not on the last evening. Work that is missing from the report is missing from what your instructor sees, and a day is enough to put most of it right.

Every four weeks, each member of the team also gives a "progress presentation" in class. It is assessed only on your presentation skills, not on how much progress you have to report; your progress is what the record above shows.

**Business casual dress is required for every formal presentation, and it is part of your grade:** it has its own row in the presentation rubric. [What to wear when you present](reference-business-casual-dress.md) says what counts and where to find it cheaply nearby. Look at it now, not the night before.

## Two commits a week

The team expects at least two commits, pushed to GitHub, from every member every week. That is a floor, not a target: most weeks you will make more.

Why a rule at all? Because a commit that has been pushed is the only work the rest of the team can see, build on or take over. Think of a relay race: the baton only counts when it is handed on.

Some weeks your work is finding something out, not writing code: reading documentation, trying a library, working out how a part of the system behaves. That is real work, and it still produces a commit. Write what you found in `Documentation/faq.md`, as a question and its answer, and commit and push that. The file's first page says how to add an entry and how to keep the file clean.

BEWARE: `Documentation/faq.md` is a reference for the team, not a diary. "Looked at the map code today" is not an entry; "How does the map decide which posts to show?", with the answer, is.

## What you write each iteration

Each developer writes a short bi-weekly report, due on the Monday an iteration ends: what you did in the iteration, what you will do next and what is in your way. The leads write their own. You hand it in through Blackboard, where the assignment that collects it has a template for each kind of report, a filled-in example of each, and the steps for writing and handing in yours. The templates and examples are Markdown files, and their tables are hard to read as plain text: open each one in VS Code and press **Ctrl+Shift+V** (on macOS, **Cmd+Shift+V**) to see it in the preview, with its headings and tables drawn. Nothing needs to be installed.

BEWARE: a filled-in report never goes into the repository, which is public: a report names people and says how their work is going. Write yours on your laptop, and never commit it. The templates are kept on Blackboard, not here, for that reason.

## What to do next

Start [02 Apply for the GitHub Student Developer Pack](02-apply-for-github-student-developer-pack.md) now, because GitHub's verification can take several days.

---

*Prepared by Simon Read with help from Claude Fable 5.2 and Claude Opus 5.6, AI models made by Anthropic.*
