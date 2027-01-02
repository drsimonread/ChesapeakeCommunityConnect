# Software Requirements Specification: [Project Name]

[Replace every passage in square brackets, and delete this line. How to fill in and maintain this document is explained in the SRS guide, `srs-guide.md`, in this folder.]

## 1. Introduction

### 1.1 Purpose

[One paragraph: what the software is for, and who this document is written for (the client, the team, next year's team).]

### 1.2 Scope

[What the software will do, and, just as important, what it will not do. A short list of each is fine.]

### 1.3 Definitions

| Term | Meaning |
|---|---|
| [Term] | [What it means in this project] |

### 1.4 References

- [Other documents this one relies on, such as the client's brief, the design document or the student guides, with links.]

## 2. Overall Description

### 2.1 Product perspective

[Where the software fits: is it new, or a continuation of an existing system? What other systems does it talk to?]

### 2.2 Users

| User class | Who they are | What they need from the software |
|---|---|---|
| [User class] | [Description] | [Main needs] |

### 2.3 Operating environment

[Where the software runs (server, operating system, Python and Django versions, database) and what users need to use it (browsers, devices).]

### 2.4 Constraints

- [Anything the team must work within: technology choices, the College's policies, accessibility (WCAG 2.1 AA), budget, hosting.]

### 2.5 Assumptions and dependencies

- [Anything taken as given that, if it turned out false, would change the requirements.]

## 3. Requirements Index

Every requirement in sections 4 and 5. Where each one stands is shown on the team's board in GitHub Projects, not here.

| ID | Title |
|---|---|
| REQ-001 | [Title] |

## 4. Functional Requirements

Group the requirements by feature, one `###` heading per feature. Each requirement is a `####` section in the format below. Number them REQ-001, REQ-002 and so on in the order they are written, across the whole document, and never reuse or renumber an identifier.

### 4.1 [Feature name]

#### REQ-001: [Short title]

**Statement:** [One sentence saying what the software does, from the user's point of view: "A visitor can..." or "The system...".]

**Reason:** [Why the client wants it.]

**Acceptance criteria:**

1. [A specific, testable outcome.]
2. [Another.]

**Source:** [Where it came from: a client meeting (with the week), an issue, an existing feature.]

**Issues:** [The requirement's card on the board, and the GitHub issues that build it, once they exist.]

**Tests:** [The requirement's test file, once it exists: `Tests/[Feature]/test_req_001_[short_title].py`. Each test in it is named for its criterion: `test_ac1_[what_should_be_true]`.]

## 5. Non-Functional Requirements

Requirements about how well the software works rather than what it does, in the same format as section 4 and numbered in the same sequence.

[Delete this note in your final document. Some requirements are rarely stated by the client, who takes them for granted or does not know to ask for them. Look for them yourselves, and write each one down like any other requirement, giving its source. The usual ones are: accessibility (every page of a College site must meet WCAG 2.1 at level AA); hosting (where the site will run, who runs that server, and what they allow and require, such as the operating system, the database, certificates and backups); security (who may sign in and see what, and secrets kept out of the repository); the privacy of personal data; and the browsers and devices that must work. Then ask the client to confirm each one: "you never mentioned it" does not mean "we do not need it".]

### 5.1 Security

[Requirements, or "None yet".]

### 5.2 Performance

[Requirements, or "None yet".]

### 5.3 Accessibility

[Requirements, or "None yet". WCAG 2.1 AA is a constraint for every page (section 2.4); list here anything more specific.]

### 5.4 Reliability and availability

[Requirements, or "None yet".]

## 6. External Interfaces

[Other systems the software connects to (such as Google Maps, an email service or the spectrometer's data files), and what it sends to and receives from each.]

## 7. Withdrawn Requirements

Requirements the client no longer wants stay in the document, moved here with the reason, so that their identifiers are never reused and anyone reading old issues or commits can still find them.

[None yet.]

---

*Template prepared by Simon Read with help from Claude Opus 5.5, an AI model made by Anthropic.*
