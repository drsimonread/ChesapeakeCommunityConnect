# Finding, Writing and Checking Requirements with Your Client

A "requirement" is something the software must do, or a quality it must have, agreed with the person it is for. Three activities produce one: "elicitation" (finding out what the client needs), documentation (writing it down so that it can be built and tested) and "validation" (checking that what was written, and later what was built, is what the client meant). This guide gives your team a routine for all three that fits our two-week iterations, where requirements arrive a few at a time and keep changing as the client sees the software grow. The format of a requirement is explained in the [SRS guide](srs-guide.md); this guide is about everything around it.

Think of a tailor making a suit. Nobody is measured once and handed a finished suit six months later. The tailor measures, pins a rough version together, has you try it on, marks what is wrong, and repeats; each fitting is short, and each one makes the next cut safer. We treat requirements the same way: a little measuring, something to try on, a fitting with the client, and another round.

BEWARE: the commonest way a project fails is by building, correctly, something the client did not want. Validation is what catches it, and it is cheapest before any code is written.

## What a requirement is, and what it is not

A requirement says what the software must do, or how well it must do it, for somebody who needs it. It does not say how we will build it, who will do the work or when.

Think of ordering in a restaurant. "A vegetarian main course with no nuts, on the table within 20 minutes" is the order: it says what the customer needs and how they will know they have it. How the dish is cooked is the kitchen's business (the recipe); "chop the onions" is a job for somebody in the kitchen; "something nice" is a wish that nobody can cook to; and "the soup was cold" is a complaint about a dish already served. Only the order is a requirement. The other four matter, but they are different things, they are written in different places, and mixing them up is the commonest mistake in a first specification.

### Three questions to ask

A statement is a requirement only if the answer to all three is yes:

1. **Does somebody outside the team need it?** A client, a user, a law or the College. If only the developers care, it is a design decision or a task.
2. **Could we tell, by using the finished software, whether it is met?** If no check could ever come out "no", it is a wish.
3. **Does it leave the "how" open?** If it names a button, a table, a library or a line of code, it is a solution, and the need is still hiding behind it.

### Examples

The examples below are about a town library's website for borrowing books, so that none of them can be copied into your own specification.

**These are requirements:**

| Statement | Why it is one |
|---|---|
| A member can renew a loan once, unless another member has reserved the book. | Somebody needs it, we can check it, and it says nothing about how. |
| A member sees the date each of their books is due. | The same. Small requirements are still requirements. |
| A member who is not signed in cannot see anybody's loans. | A requirement may say what must *not* happen. |
| A search for a title shows its results within two seconds, with 10,000 books in the catalogue. | It says how well, not what: a "non-functional" requirement. The number is what makes it checkable. |
| Every page can be used with the keyboard alone. | Non-functional again, and it comes from a law, not from the librarian. |
| The site runs on the library's existing server, which has Python and PostgreSQL. | A "constraint": it does limit how we build, but it is the client who imposes it, so it is theirs and we record it. |

**These are not, though each is often written as one:**

| Statement | What it is | Where it belongs | The requirement behind it, if there is one |
|---|---|---|---|
| Add a "Renew" button to the loans page. | A solution | The design, or nowhere | A member can renew a loan (ask the client why they want the button). |
| Store loans in a table with the member's ID and the book's ID. | A design decision | The design document or the code | None; the client never needs to know. |
| Use Bootstrap for the pages. | A technology choice made by the team | The design document | None, unless the client insists on it; then it is a constraint. |
| The site should be easy to use. | A wish | Your notes, until it is made checkable | A new member can borrow a book without help in under two minutes. |
| The site should be fast. | A wish | Your notes | The two-second search above. |
| Set up the database on the VM. | A task | An issue | None; it is work, not behaviour. |
| Finish the loans page by Friday. | A deadline | The iteration plan | None. |
| Our fastest typist will write the search. | An assignment of work | An issue | None. |
| Renewing a reserved book gives an error page. | A fault report | An issue marked as a fault | It points at a requirement that already exists (or shows that one is missing). |
| Sign in, borrow a book, open "My loans": the due date is three weeks from today. | A test, or an acceptance criterion | Under the requirement it checks | The requirement is "A loan lasts three weeks"; this is how we know it is met. |
| Most members will use their phones. | An assumption | The assumptions section of the specification | It may lead to one: "Every page works on a screen 360 pixels wide". |
| The library wants more young people to borrow books. | A goal of the client's business | The introduction to the specification | Several, once we ask what would help; the goal itself cannot be built. |

Notice that the last column is often empty. Not everything said in a meeting is a requirement, and a specification gets worse, not better, when design decisions and tasks are dressed up as requirements to make it look thorough.

BEWARE: clients talk in solutions. "Add a button", "send me an email", "make it like the old one" are all solutions, and each hides a need. Ask "what would that let you do?" until you reach something that passes the three questions; then write that down, and keep the client's suggestion in your notes as one possible way of meeting it.

### The distinctions that cause most trouble

- **Requirement or design?** The requirement is what the client could change their mind about; the design is what we could change without the client noticing. If we could replace it with something else and the client would be just as happy, it was design.
- **Requirement or acceptance criterion?** The requirement is the promise ("a member can renew a loan once"); the criteria are the particular cases that show the promise is kept (a first renewal works; a second is refused; a reserved book cannot be renewed). One requirement usually has several criteria.
- **Requirement or task?** A requirement is true of the software for as long as the software exists. A task is finished once and then forgotten. "Members can reset their password" is a requirement; "write the password reset page" is the task that satisfies it.
- **Requirement or fault?** A fault is the software failing to do something a requirement already says. If you cannot find the requirement it breaks, you have found a missing requirement, not just a fault; write the requirement first.
- **Functional or non-functional?** Both are requirements. A functional one says what the software does; a non-functional one says how well (how fast, how safely, for whom). Non-functional ones are the easiest to leave as wishes, so they need a number or a standard more than any other kind.

Critical Thinking: sort these six statements about a bus company's timetable app before you read on. Which are requirements? (a) A passenger can see the next three departures from a chosen stop. (b) Use the company's blue for the headings. (c) The app must be reliable. (d) Departure times come from the company's existing timetable file, which is replaced every night. (e) Fix the crash on the route page. (f) A passenger can find their stop without typing its name.

Only (a) and (f) are requirements as they stand. (d) is a constraint, and worth recording as one. (b) is design, unless the company's brand rules demand it, in which case it too is a constraint. (c) is a wish until somebody says what "reliable" means in numbers. (e) is a fault report. Obviously, then, the same sentence can change its kind depending on who insists on it, which is why we always record where a requirement came from.

Simon says: when in doubt, leave it out of the specification and put it in your notes. A short specification of real requirements is worth more than a long one padded with design and tasks, because every line in it is a promise we will be held to.

## Before you start

You need:

- Your team's specification, `Documentation/Requirements/srs.md`, and the guide to its format (the [SRS guide](srs-guide.md)).
- The [software development flow](../Onboarding/reference-software-development-flow.md), which explains the two tracks: requirements are prepared one iteration ahead of the developers who build them.
- To know who holds each role this semester: the QA lead and the project lead.

## How the three activities fit an iteration

Each iteration, the requirements track prepares what the developers will build in the *next* one. The work has a rhythm:

| When | What happens | Who |
|---|---|---|
| Days 1 to 4 | Elicit: gather needs from the review just held, from the client and from the existing system (Part 1) | QA lead, with one or two others |
| Days 3 to 6 | Document: write each need as a Draft requirement (Part 2) | Whoever heard it, reviewed by a teammate |
| Mid-iteration check-in (20 minutes) | Validate the Drafts with the client (Part 3) | QA lead |
| Days 8 to 10 | QA lead writes the acceptance tests, with the developers' help; issues are raised; the requirement becomes Ready | QA lead |
| Last day: review | Validate what was *built*: the client sees it working; their reactions start the next round | Everyone |

Notice that the loop never closes. The review at the end of one iteration is the first elicitation session of the next, which is exactly how the process copes with requirements that arrive in stages.

## Part 1: Elicit

Clients rarely hand over requirements. They describe problems, wishes and half-solutions, and it is our job to find the needs underneath.

### Where requirements come from

| Source | What it is good for | Watch out for |
|---|---|---|
| A meeting with the client | New needs, priorities, the reasons behind them | Hearing a solution ("add a button") and missing the need |
| The iteration review | Reactions to working software: the most reliable source there is | Remarks made in passing that nobody writes down |
| Watching someone use the system | What people actually do, as opposed to what they say they do | Helping them; stay quiet and take notes |
| The existing system | What the software already does, whether or not anyone wrote it down | Treating a bug as a requirement |
| Earlier documents and meeting notes | What past teams agreed | They contradict each other; the newest is not always right |
| The people who will use it (students, contributors, the public) | Needs the client cannot speak for | Promising them things the client has not agreed |

### Step 1: Prepare for the meeting

A client's time is the scarcest thing in the project. Twenty prepared minutes beat an unprepared hour.

1. Decide what this meeting is for: one or two features, not the whole system.
2. Read what is already written about those features: the requirements in `Documentation/Requirements/srs.md` (especially their open questions, in square brackets) and the notes of earlier meetings.
3. Write down no more than 10 questions, most important first.
4. Prepare something to look at: the running site, a sketch on paper, or two alternatives side by side.
5. Agree who asks the questions and who takes notes. One person cannot do both well.
6. Send the client the questions a day or two ahead.

### Step 2: Ask questions that find the need

1. Start with what the client is trying to get done, not with the software: "Talk us through the last time you compared two spectra."
2. Ask open questions ("How do you decide what gets approved?") before closed ones ("Should approval send an email?").
3. When you are given a solution, ask what it is for: "What would that button let you do that you can't do now?" Ask "why" until you reach something that is not about the software.
4. Ask for an example with real names and numbers. "A student uploads Tuesday's run of the Taq sample" tells you more than "users upload data".
5. Ask what would make it wrong: "What should happen if the address can't be found?" Most of a requirement's acceptance criteria come from questions like this.
6. Ask who else is affected, and whether you may talk to them.
7. Ask what matters most: "If we could finish only one of these this month, which?"
8. Before you leave, read your notes of the decisions back to the client and ask, "Have we got that right?"

Simon says: show, don't ask. People are poor at describing what they want and very good at saying what is wrong with what is in front of them. A rough sketch that the client can scribble on is worth a page of questions.

BEWARE: never ask "Would you like...?" about a feature. The answer is always yes, and it tells you nothing. Ask what they would give up for it.

### Step 3: Record it the same day

1. Write up the notes within 24 hours, while you still remember what the shorthand meant.
2. Use the same headings every time: the date, who was there, what was shown, what the client said (in their words, where the wording matters), what was decided, and the questions still open.
3. Save the notes in the repository, in `Documentation/Meetings with Client`, in a file named with the date first, such as `2027-02-03-client-meeting.md`.
4. Send the client a short summary of the decisions and open questions, and ask them to correct anything that is wrong.
5. Commit the notes through an issue and a branch, like any other change.

The notes are evidence. Every requirement names its source, and "client meeting, Feb. 3" is only useful if someone can open the notes of Feb. 3 and find it.

## Part 2: Document

### Step 4: Turn notes into Draft requirements

1. Go through the notes and mark every statement of something the software must do or be.
2. For each, check whether `Documentation/Requirements/srs.md` already has a requirement for it. If so, the note is a change to that requirement (Part 4), not a new one.
3. Write each new one as a Draft, in the format the [SRS guide](srs-guide.md) sets out: a statement from the user's side, the reason, numbered acceptance criteria and the source.
4. Where you do not yet know what would count as success, write the question in square brackets as a criterion, and take it to the next check-in.
5. Add any new term to the definitions in section 1.3, and use that one word for the thing everywhere. (Our clients' documents call the same thing a "forum", an "upload", a "submission" and a "project"; pick one.)
6. Put anything that is not a requirement where it belongs: a design idea goes on an issue, a constraint goes in section 2.4, an assumption in section 2.5.

### Step 5: Write only as much as the next step needs

With requirements arriving in stages, the trap is to write everything in full at once and watch most of it go stale. Write in three depths:

| Horizon | How much to write | Its card on the board |
|---|---|---|
| The next iteration | Everything: statement, reason, full criteria, tests | Agreed, then Ready |
| The one or two after that | Statement, reason and the criteria you know; open questions for the rest | Draft |
| Later | One line: a statement and a source, so that the idea is not lost | Draft |

A requirement gains detail as it comes nearer to being built, because that is when the client's answers are freshest and least likely to change.

### Step 6: Cut requirements into thin slices

A requirement must be small enough to build in one iteration. When it is not, cut it into slices that each give the client something they can use and judge:

1. Find the simplest version that is still useful end to end. "A visitor can filter the map by one tag" is useful; "the filter panel is drawn" is not.
2. Make that the first requirement.
3. Write each addition (several tags at once, filtering by status, remembering the choice) as a requirement of its own that builds on it.
4. Order the slices with the client, and build them in that order.

Obviously, the first slice will look thin. That is the point: the client sees it working two weeks later, and what they say about it shapes the slices that follow, which is cheaper than discovering in April that the whole design was wrong.

### Step 7: Agree the order of work

1. Keep the requirements that are not yet built in an order of importance, agreed with the client.
2. Ask the client to sort each new requirement into "must have", "should have" or "could have" for the coming release.
3. Record that with labels on the requirement's GitHub issues, not in the specification, because priority changes far more often than the requirement does.

## Part 3: Validate

"Validation" asks whether we are building the right thing. ("Verification", the QA lead's tests, asks whether we built the thing right. A requirement can pass every test and still be the wrong requirement.) We validate twice: the words before building, and the software after.

### Step 8: Check each Draft within the team

Before the client sees a Draft, a teammate who did not write it reads it against this list:

1. **One need:** does it say one thing? (Look for "and".)
2. **Clear:** would two people read it the same way?
3. **Checkable:** could someone watch each criterion happen and say yes or no?
4. **Necessary:** does it have a reason, and a source?
5. **Possible:** can we build it, in one iteration, with what we have?
6. **Consistent:** does it contradict another requirement, or use a different word for the same thing?
7. **About what, not how:** does it leave the design to the developers?

### Step 9: Walk the client through it

At the mid-iteration check-in:

1. Take one requirement at a time, starting with the ones to be built next.
2. Read the statement and each criterion aloud, or show them on screen.
3. For each criterion, give an example with real data: "Dr. Sherrer uploads a .txt file; the site refuses it and says only .csv files are accepted. Is that right?"
4. Where the requirement is about how something looks or flows, show a sketch or a page of the running site instead of describing it.
5. Ask the open questions in square brackets, and write down the answers.
6. Ask, "Is anything missing?" and "Is there anything here you would not miss?"
7. When the client agrees that it says what they mean, move its card on the board to Agreed, and record the date and the meeting in its source.

Notice that examples do the real work. "Passwords must be secure" gets a nod from everyone; "a password of 9 characters is refused" gets "really? that seems short", and now you have learned something.

### Step 10: Let the tests have the last word

1. The QA lead writes an acceptance test for each criterion of an Agreed requirement.
2. If a test cannot be written for a criterion, the criterion is not checkable: it goes back to Step 4.
3. When the tests exist (and fail, because nothing is built), and the issues are raised, the requirement is Ready.

How to write those tests, mark them and run them is the subject of the companion guide, ["Writing and Running Tests for Your Requirements"](../Testing/testing-guidelines.md).

### Step 11: Validate the software at the review

1. Demonstrate each Verified requirement to the client, on `development`, following its acceptance criteria.
2. Better still, hand over the keyboard and watch the client use it.
3. Record three things for each: accepted as it is; accepted, with a wish for more; or not what was meant.
4. Write every remark down as it is made. Each one is the raw material of Part 1 for the next iteration.

## Part 4: Requirements that arrive and change in stages

### When the client changes their mind

That is the process working, not failing. How you record the change depends on how far the requirement has travelled (the [SRS guide](srs-guide.md), Part 6):

- not yet Ready: edit it;
- Ready: it goes back to Agreed, and its tests and issues are revised;
- Built or later: write a new requirement that replaces it, and leave the old one in place.

### When a need arrives in the middle of an iteration

1. Write it as a Draft straight away, so that it is not lost.
2. Do not start building it. The iteration's work was chosen at planning.
3. Take it to the next check-in like any other Draft.
4. If the client says it cannot wait, it replaces something of the same size in this iteration, and the client chooses what.

### When you inherit requirements

Both projects start with a specification gathered from earlier years' documents, in which every requirement is a Draft, because nobody recorded what was agreed or tested.

1. Do not try to agree it all at once. Take one feature for each check-in, starting with the features you will work on first.
2. For each requirement, check the site: does it already do this? Record what you find on an issue labelled `requirement-capture`.
3. Take its open questions to the client.
4. Where the site does something no requirement describes, write a Draft for it, with "existing feature" as its source.
5. Where the old documents disagree, ask the client; do not choose for them.

### When the client is not available

1. Send the questions in writing, as short as possible, with a date by which you need the answer.
2. Meanwhile, work on what does not depend on the answer: maintenance, capturing the existing system, and spikes.
3. If you must go on, write down the assumption you are making in the requirement, in square brackets, and leave it at Draft. Build only the part the assumption cannot change.
4. Never mark a requirement Agreed because nobody objected. Silence is not agreement.

## Who does what

| Role | Elicit | Document | Validate |
|---|---|---|---|
| QA lead | Plans and leads client meetings; keeps the list of open questions; asks the "what if it goes wrong" questions | Keeps `Documentation/Requirements/srs.md` consistent; reviews every Draft; checks that every criterion can be tested | Runs the check-in with the client; writes the acceptance tests; runs the demonstration at the review |
| Project lead | Reports what the client said about each release | Records which requirements each release contains | Confirms the client's acceptance before a release |
| Every developer | Takes notes at reviews; reports what they learn while building | Writes Drafts for what they hear; reviews a teammate's | Says so, at once, when a requirement cannot be built as written |

## If something goes wrong

**The client says "I'll know it when I see it".** Believe them, and give them something to see: a sketch, or the thinnest slice you can build in one iteration (Step 6).

**The client asks for everything, and all of it is a "must have".** Ask them to put the requirements in order, one above another, with no ties. An order always exists, even when the labels do not help.

**Two people on the team heard different things at the same meeting.** That is why Step 2 ends by reading the decisions back, and why Step 3 sends a summary. Ask the client which was meant, and correct the notes.

**The client approved a requirement and dislikes what was built.** Check the acceptance criteria. If the software meets them, the requirement was wrong: write a new one that replaces it (Part 4), and look for what an example or a sketch would have caught at Step 9. If it does not meet them, it is a bug.

**A requirement has sat at Draft for three iterations.** Either it is not important (ask the client whether to withdraw it) or its open question is not being asked. Put it first on the next check-in's list.

**The developers have run out of Ready requirements.** The requirements track has fallen behind. Move people onto it for an iteration, and give the developers maintenance, requirement capture and spikes meanwhile.

**The notes of a meeting were never written up.** Write what you remember now, mark it as written from memory with today's date, and send it to the client to correct.

## What to do next

Choose the feature your team will work on first, find its requirements in `Documentation/Requirements/srs.md`, and prepare a first check-in with the client around their open questions (Step 1). When a requirement is Agreed, go on to ["Writing and Running Tests for Your Requirements"](../Testing/testing-guidelines.md).

## Sources

- [ISO/IEC/IEEE 29148: Systems and software engineering, requirements engineering (ISO)](https://www.iso.org/standard/72089.html)
- Karl Wiegers and Joy Beatty, "Software Requirements", 3rd edition, Microsoft Press, 2013.
- Gojko Adzic, "Specification by Example", Manning, 2011.
- Mike Cohn, "User Stories Applied", Addison-Wesley, 2004.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
