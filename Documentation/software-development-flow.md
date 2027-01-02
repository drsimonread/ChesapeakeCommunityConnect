# Software Development Flow

This is how the teams in COSC 401/402 work over their two semesters, from understanding what to build to releasing it. It is the reference behind the onboarding guides: [01 How the team works](Onboarding/01-how-the-team-works.md) is the short version, and this is the full one. The week numbers and sizes in it are starting points, and your instructor may change them as the semester shows what works.

The central problem is a familiar one. Writing a full requirements specification before anyone writes code wastes most of the first semester, but writing code with no specification produces software nobody asked for. Think of building a house while the clients are still deciding on the upstairs: the builders can lay the foundations and frame the ground floor, provided the architect stays a few rooms ahead of them. So the flow below runs two tracks side by side, a "requirements track" that stays one iteration ahead and a "development track" that builds only what the requirements track has made ready.

## 1. The shape of the year

Both semesters are divided into two-week "iterations" (short, fixed periods of work that each end with something that runs). A 14-week semester gives seven iterations; adjust the table to fit the calendar. Both teams keep the same calendar, so that planning days, reviews and releases fall on the same dates.

| Weeks | COSC 401 (first semester) | COSC 402 (second semester) |
|---|---|---|
| 1 to 2 | Iteration 1: onboarding (the guides in `Documentation/Onboarding`), learn the inherited system, baseline the specification | Iteration 1: re-establish the environment, review the spring plan with the client, re-baseline the specification |
| 3 to 4 | Iteration 2 | Iteration 2 |
| 5 to 6 | Iteration 3 | Iteration 3 |
| 7 to 8 | Iteration 4, then the mid-semester release | Iteration 4, then the mid-semester release |
| 9 to 10 | Iteration 5 | Iteration 5 |
| 11 to 12 | Iteration 6 | Iteration 6 (feature freeze at its end) |
| 13 to 14 | Iteration 7, then the end-of-semester release | Iteration 7: stabilise, final release and handover to next year's teams |

The first iteration has no separate deadline for the onboarding guides and no checklist. Instead, every student takes multiple-choice quizzes on the main skills the projects need (HTML, CSS, JavaScript, Python, Django and git), and one more on how the team works, which is on the onboarding guides that are not about setting up (guide 01, guide 14 and guides 16 to 21). Setting up VS Code and the Google Cloud VM is assumed, not quizzed. The quizzes count towards the grade, and every student takes them in both semesters.

Students write requirements from the start; there are no ready-made requirements to build first. They work from the specification already in the repository and from the guides and the worked example beside it, in `Documentation/Requirements`: the [requirements guidelines](Requirements/requirements-guidelines.md), the [SRS guide](Requirements/srs-guide.md) and the [SRS example](Requirements/srs-example-authentication.md). The instructor reviews each team's first requirements with them after the first iteration.

Notice that the first semester does not end the project: it ends a release. Everything the teams leave in the repository at the end of COSC 401 is what they pick up in COSC 402, so the end-of-semester release has to be in a state someone could work from in January.

## 2. Roles

Every student is a developer. On top of that, each team has two leads. Roles are assigned for the whole semester, so that the team has continuity, and change at the end of it, so that over the two semesters of the course a student holds more than one.

| Role | Responsibility |
|---|---|
| Client (the instructor, or the project's sponsor) | Says what the software is for; agrees requirements; accepts or rejects each release |
| QA lead | Is the team's liaison with the client: arranges the meetings, sends what is to be agreed, shows each release and collects the response, and approves issues on the client's behalf. Runs the requirements track: gathers the client's needs, writes requirements and keeps the specification consistent. Keeps the acceptance test plan. Turns each requirement's acceptance criteria into tests before it is built, with the developers' help, and verifies it after. Finds work for the students working in QA. Writes a bi-weekly report on the requirements and on what the tests show |
| Project lead (who is also the development lead) | Runs the development track: leads the team in choosing which Ready requirements to build, and checks in with developers to see that their work is progressing. Reports every stall, any action taken on it and any change of plan to the instructor in a bi-weekly report. Keeps `development` working, prepares each release and its notes, and merges `development` into `main` to make it |
| Developers (everyone) | Take issues, build on their own branches, merge into `development` under "You break it, you fix it." Keep the unit tests and the notes on them, and help the QA lead to write the acceptance tests. Each writes a short bi-weekly report |

The project lead merges `development` into `main`, on their own initiative. They tell the QA lead, so that QA can ask the client for a response, and report the release to the instructor in their bi-weekly report, which nobody but the instructor sees.

## 3. The two tracks

### The requirements track (one iteration ahead)

During each iteration, the QA lead and anyone not fully occupied with development prepare the requirements for the *next* iteration:

1. Meet the client (or read their feedback on the last demo) and record new needs as draft requirements.
2. Write each one up with an identifier, a statement, a reason and acceptance criteria (section 4).
3. Check it with the client until they agree it says what they mean.
4. Write its acceptance tests (the QA lead, with the developers' help).
5. Raise the GitHub issues that will build it, and move its card to **Ready** on the team's board (section 4).

### The development track (this iteration)

During the same iteration, the developers build the requirements made Ready in the previous one:

1. At iteration planning, the team, led by the project lead, chooses which Ready requirements to build. Each developer takes an issue and agrees a rough size for it with the project lead: small (about a class), medium (about a week) or large (the whole iteration). The size is written on the issue.
2. Each developer makes a branch `issue_number-username` from `development`, builds, commits with the issue number and requirement identifier in the message, and merges into `development` once the work is functional and secure (onboarding guides 13 to 17).
3. Throughout the iteration, the project lead checks in with the developers to see that progress is being made, and at the end of each iteration sends the instructor a short report: every stall (an issue whose owner has made no commits), and what was done about it. Every member of the team is expected to push at least two commits every week; a week spent finding something out is recorded as a question and its answer in `Documentation/faq.md`, which is kept clean as a reference. When a stall has lasted a week, the project lead sends the instructor a message at once, without waiting for the report, and the instructor acts on it. The project lead may move work between people, or back to Ready for a later iteration, whenever the check-ins show it is needed, and says so in the same report.
4. The QA lead runs the acceptance tests against `development`, and moves a requirement's card to **Verified** when they pass.
5. At the iteration review, the team demonstrates the Verified requirements to the client.

The sizes are for planning and for the project lead's presentations, where comparing them with what happened shows the team how well it judges its own work. They play no part in grading (section 9).

### Handing work on

Sooner or later somebody will not get round to a piece of work that matters. Passing it on is ordinary, not an admission, and it is done quietly:

1. The owner (or the project lead, after asking them) removes their name from the issue.
2. They add one line to the issue: where the work stands, and which branch holds it.
3. Whoever takes it makes their own `issue_number-username` branch from that branch, so that both people's commits stay on record.

There is no label and no announcement in class. The reassignment appears only in the project lead's bi-weekly report to the instructor.

### What developers do while requirements are not ready

The danger in any flow like this is developers standing idle because the requirements track is behind. Three kinds of work never wait for a Ready requirement:

- **Maintenance:** fixing bugs and broken builds in what already exists (for example the conflict markers and deleted files of issues #53 and #28).
- **Reverse-engineering:** documenting what the inherited system already does as requirements, so that the specification describes the real software. This is ideal work in the first iteration and early in COSC 401.
- **Spikes:** short, time-limited experiments that answer a technical question the requirements track needs answered (such as "can the Google Maps API show 500 markers quickly enough?"). A spike ends with a written answer on its issue, and its code is thrown away or kept only if a later requirement needs it.

Label these issues `maintenance`, `requirement-capture` and `spike`, so that they are easy to find and do not need a requirement identifier.

A developer who still has nothing to do (it should be rare) joins QA, and helps it turn what it finds into new work for the team in the shape of approved issues. An issue is approved by the QA lead, who is the team's liaison with the client.

### What QA does while nothing is waiting to be tested

The QA lead finds work for the students working in QA; it is not the project lead's job. Work that never waits for a requirement to be built includes:

- writing the tests still missing for known faults (the issues under "Tests to write for the faults" in each repository);
- doing the manual checks, and writing new ones;
- extending the browser tests;
- checking that every Agreed requirement's criteria can be tested at all, and sending back those that cannot;
- raising what testing finds as issues, for approval by the QA lead, as the team's liaison with the client.

## 4. The requirements specification

### Where it lives

The specification is a Markdown file in the repository, `Documentation/Requirements/srs.md`, edited through the same issue-and-branch routine as the code. That way every change to a requirement has an issue, a branch, an author and a date, which is exactly the record a specification needs, and nobody has to email a Word document around.

Each team repository already has a specification in this format, with a concordance back to the earlier documents. The students take it over: they check it, correct it and carry it forward, with the requirement tests in `Tests`. An earlier document is removed only once the students have checked the new specification against it.

### What a requirement looks like

Each requirement is a short section of its own:

```markdown
### REQ-014: Filter organisations by county

**Statement:** A visitor can filter the organisations shown on the
map by county.
**Reason:** The client's users look for organisations near them, and
most know their county rather than a postcode.
**Acceptance criteria:**
1. The map page offers a list of the counties that have at least one
   organisation.
2. Choosing a county shows only that county's organisations, on the
   map and in the list.
3. Choosing "All counties" shows every organisation again.
**Source:** Client meeting, Week 3
**Issues:** #118, #119
**Tests:** `Tests/Map/test_req_014_filter_by_county.py`
```

Identifiers are never reused or renumbered, even when a requirement is withdrawn, because issues, commits and tests refer to them.

### How a requirement moves through its life: the board

Where a requirement stands is not written in the specification. It is shown on the team's "kanban board" in GitHub Projects: a set of columns, one for each stage, with a card for each requirement that moves from left to right as the work is done. The specification says what was agreed; the board says how far it has got. Keeping the two apart means there is one place to look for each, and nothing to keep in step.

Each requirement has one card: an issue labelled `requirement`, whose title is the requirement's identifier and title (`REQ-014 Filter organisations by county`) and whose text links to the requirement in `srs.md`. The issues that build the requirement are its sub-issues, so the card shows how many are finished.

| Column | Meaning | Who moves the card on |
|---|---|---|
| Draft | Written down, not yet agreed | QA lead, after checking with the client |
| Agreed | The client confirms it says what they mean | QA lead, once the acceptance tests exist |
| Ready | Has acceptance criteria and tests, and issues to build it | The team, by choosing it at iteration planning |
| In progress | Chosen for this iteration and being built | Its developers, when all its issues are merged into `development` |
| Built | Merged into `development` | QA lead, when its tests pass |
| Verified | Its acceptance tests pass on `development` | QA lead, when the client has seen it in a release and accepted it |
| Accepted | The client has seen it working in a release, and said so | Nobody: it has arrived |

Every card starts in Draft, including the cards for features that already exist: the specification each team inherits was written from the earlier documents and the code, and no client has yet agreed it. In its first iteration each team's QA lead takes those requirements to the client and moves each card on as it is confirmed.

A requirement the client no longer wants is "withdrawn": its card is closed, and the requirement stays in the specification, in the section for withdrawn requirements, with the reason.

### Definition of Ready and Definition of Done

A requirement is **Ready** when:

- it has an identifier, a statement, a reason and numbered acceptance criteria;
- the client has agreed it;
- the QA lead has written (failing) acceptance tests for it;
- it is small enough to build in one iteration, or has been split until it is;
- its GitHub issues exist and refer to it.

An issue is **Done** when:

- its code is merged into `development`, and `development` still runs and is still secure;
- its unit tests are written or brought up to date, with the notes on them;
- its tests pass, and it has not broken any test that passed before;
- the specification, `readme.md` and the onboarding guides are updated if the change affects them;
- the issue is closed with a comment saying which requirement it served and what changed.

### Changing a requirement

Requirements change; the flow makes the change visible rather than preventing it.

- A **Draft** or **Agreed** requirement is simply edited.
- A **Ready** requirement that changes goes back to **Agreed**, and its tests and issues are revised before it is chosen again.
- A **Built**, **Verified** or **Accepted** requirement is never edited in place. The change becomes a new requirement (REQ-031: "Filter organisations by county and by category") that refers to the old one, so that the record shows what was built, when, and why it changed.

## 5. Traceability

A "traceability matrix" answers the question "which code and which tests exist because of which requirement?" Rather than maintaining one by hand, the flow builds it from habits the teams already have:

- every issue names its requirement (`REQ-014`) in its description;
- every commit message starts with the issue number and names the requirement (`#118 REQ-014 Add the county filter`);
- every acceptance test names its requirement in its docstring or test name.

A short script (a good spike for the first iteration) can then search the issues, the git log and the tests for each identifier and write `Documentation/Requirements/traceability.md`. The QA lead runs it before each release.

### Two kinds of testing

The teams keep two sets of tests, each with its own document and its own script.

| | Acceptance tests | Unit tests |
|---|---|---|
| What they check | That the site does what each requirement says | That each small piece of the code works on its own |
| Kept by | QA | The developers |
| Their document | An acceptance test plan in the traditional format, which refers to the requirements and to the actual tests | Notes on the unit tests: what is covered, what is not, and the rules the team keeps |
| Their script | Runs every acceptance test and writes a summary, requirement by requirement | Runs every unit test and writes a summary, app by app, with statement and branch coverage from `coverage.py` (reported; there is no target) |

Both scripts are run before every merge into `development`, by whoever is merging, on their own branch with `development` already merged into it: no test that passed before may fail. GitHub then runs both scripts again by itself, on a clean machine, whenever anything is pushed to `development` (the **Actions** tab shows each run), so a merge that breaks a test is seen within minutes. Your instructor supplies a template and an example of each. The summaries go into the acceptance test plan, the notes on the unit tests and the QA lead's bi-weekly report.

## 6. Branches and releases

The branch rules stay as they are:

- `main` holds released software, which is what the client is asked to respond to;
- `development` is where finished work comes together, and must always run;
- each piece of work happens on a branch `issue_number-username` made from `development`, merged back into `development` by its author, and never deleted.

Requirements work follows exactly the same rules: a requirements change is an issue, a branch and a merge into `development`, like any other change. The specification on `main` is therefore always the specification of the released software, and the one on `development` is the specification being worked towards.

The acceptance tests guide a release; they do not gate it. For flexibility, the project lead may release a version that does not meet every known requirement, provided it is secure and runs; the release notes list what is missing as known problems. The same condition governs every merge into `development`.

At each release (mid-semester and end of semester):

1. The project lead announces a freeze: only fixes are merged into `development` until the release is done.
2. The QA lead runs every acceptance test and the traceability script.
3. The project lead, on their own initiative, merges `development` into `main` and tags the merge commit with the release's number (`v0.0.1`, `v0.0.2` and so on: three parts with a `v` in front, the usual form on GitHub). Nobody's permission is needed.
4. The project lead writes release notes (the requirements in the release, and any known problems) in `Documentation/Releases/`, and tells the QA lead that the release is made.
5. QA shows the release to the client (by email, with the working software to look at, if a meeting cannot be had) and asks for a response. As the client accepts each requirement, its card moves to Accepted.
6. The project lead reports the release to the instructor in that week's report.

## 7. Meetings in each iteration

| When | Meeting | Length | Purpose |
|---|---|---|---|
| Day 1 | Iteration planning | 50 minutes | Choose Ready requirements, take issues, agree the iteration's goal |
| Each class | Stand-up | 10 minutes | Each person: what I finished, what I am doing next, what is blocking me |
| Mid-iteration | Requirements check-in with the client | 20 minutes | Agree the drafts for next iteration |
| Last day | Review | 30 minutes | Demonstrate Verified requirements to the client |

There is no written report from the team as a whole. In each progress presentation, and in the final one, the project lead says plainly which of the team's goals were met and which were not, and how good the team's sizing was: how the size given to each piece of work compared with what it took. The instructor does not grade the team's overall progress (section 9), so there is nothing to gain by overstating it, and an honest account is what makes the next plan realistic.

A client's time varies, and a client is not always able to come to class. Clients will usually answer email, especially when there is a prototype that is visibly making progress. So the check-in and the review may be held by email: send the client what is to be agreed, with the working software to look at, and record the reply on the requirement's card. Showing progress is also how a team keeps its client's interest.

## 8. Across the two semesters

The year has a different emphasis in each half:

- **COSC 401** puts more weight on the requirements track: in Iterations 1 and 2, roughly half of each team captures the existing system as requirements while the rest fix what is broken and get the environment working. By the end of the semester, the specification should describe the real software, and the backlog of Ready requirements should cover at least the first iteration of COSC 402.
- **COSC 402** puts more weight on the development track: requirements work continues, but most of it is refining and splitting requirements already agreed. Iteration 6 ends with a feature freeze, and Iteration 7 is for fixing, documenting and handing over.
- **The handover** at the end of COSC 402 is a release like any other, plus a short `Documentation/handover.md` for next year's teams: what works, what is half-built (and on which branches), which requirements are Ready but unbuilt, and what the team would do next.

## 9. Evidence for assessment

Because everything goes through issues, branches and commits, each student's contribution is visible without extra paperwork:

- requirements they wrote or revised (commits to `srs.md`);
- issues they closed, and the requirements those served;
- tests they wrote;
- their own bi-weekly reports;
- their role's duties for each iteration (planning notes, the project lead's and the QA lead's bi-weekly reports, release notes).

A template and a filled-in example of each of these documents is in the folder it belongs to, under `Documentation` ("The project's documents" in [00 Start here](Onboarding/00-start-here.md) lists them). The bi-weekly reports are the exception: their templates and examples are on Blackboard, with the assignment that collects each report, so that no report can be committed here by mistake.

Whether work was finished "on time", or within the size written on its issue, is never used in place of auditing how difficult the work actually was. A hard problem that overran may be the stronger contribution; an easy one finished early earns no credit for its punctuality. The sizes and the check-ins exist to help the team plan, not to grade it.

The team's overall progress is not graded, which is what lets the project lead be honest, in each presentation, about the goals that were missed.

There is no team grade. Every part of the grade is each student's own. At a presentation each member of the team presents in turn, and is graded on their presentation skills, not on the progress they report: progress is assessed elsewhere, from the record above.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
