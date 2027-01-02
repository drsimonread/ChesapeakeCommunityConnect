# Issue Handover Note

## How to use this page

This template is not a file to copy whole, as the other templates are. It holds two pieces of text, each in a box, to paste into GitHub: the first into a new issue, the second into a comment when you pass an issue on. The boxes show the text exactly as it must be pasted, marks and all (the `**` and `##` are what make GitHub show bold text and headings).

1. Click the copy button at the top right of the box (or select everything inside the box and copy it).
2. On GitHub, open a new issue (for the first box), or click in the comment box at the foot of the issue you are passing on (for the second).
3. Paste the text.
4. Replace every passage in square brackets with your own words, and delete the brackets.
5. Click **Preview** to see it as others will.
6. Click **Create** (for an issue) or **Comment** (for a note).

## The issue

Title: `REQ-[number] [what the work is, in a few words]` (for work with no requirement, start with its label instead: `maintenance`, `spike` or `requirement-capture`).

```markdown
**Requirement:** REQ-[number], [title] (criteria [numbers])
**Size:** [small, medium or large], agreed with the project lead

## What to do

[Two or three sentences. Say what must be true afterwards, not how to do it.]

## Done when

- [the acceptance tests that must pass, by name]
- `bash Tests/run-and-summarise.sh` and `bash Tests/run-unit-tests.sh` end in `OK`, with no test failing that passed before
- [any guide or document that must be updated]
```

Sizes: small is about a class, medium about a week, large the whole iteration. They are for planning; nobody is graded on them.

## The handover note

When you pass an issue on, remove your name from it and add this as a comment. It is one line each, and it is ordinary: nobody need explain why.

```markdown
**Handing on.**
- **Where it stands:** [what works, what does not]
- **Branch:** `[issue_number-username]`
- **What is left:** [the next thing to do]
- **Watch out for:** [anything that surprised you]
```

Whoever takes it makes their own branch from that branch, so both sets of commits stay on record.
