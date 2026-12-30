# Iteration 2 Report: Shelfmark

**Dates:** 2027-02-01 to 2027-02-15

This is the team's own account of the iteration, and it is honest: the team's overall progress is not graded, so a goal that was missed is simply written down as missed. Describe the work, not the people; name nobody for a goal that was not met.

## Goals

| Goal | Met? | Evidence |
|---|---|---|
| REQ-012 Search the catalogue by title | yes | #44 and #45 merged; all three acceptance tests pass; Verified on 2027-02-11 |
| REQ-007 Renew a loan once | partly | A first renewal works and a second is refused (#41 merged). Criterion 3, refusing a reserved book, is not built because reservations do not exist yet |
| REQ-015 Every page works with the keyboard alone | no | Only the loans page was started (#47), and it is not finished |

## What was demonstrated at the review

The librarian searched for three titles and renewed a loan. She was pleased with the search and asked for it to find authors as well (recorded as a new Draft, REQ-018). She had not realised a renewal could be refused, and asked that the page say why.

## What moves to the next iteration

| Work | Why it was not finished |
|---|---|
| REQ-007, criterion 3 | It depends on reservations (REQ-009). The requirement has been split: REQ-007 now covers criteria 1 and 2, and the rest is REQ-019. |
| REQ-015 | It was sized as one large issue and is really one issue for each page. Little was done on it in the first week. It is split into five issues for Iteration 3. |

## The state of the software

- **`development` runs:** yes
- **The tests:** `Ran 68 tests ... OK (skipped=9, expected failures=13)`

## Requirements

- **New Drafts:** REQ-018 (search by author), REQ-019 (a reserved book cannot be renewed)
- **Agreed with the client:** REQ-009 (reserve a book), REQ-018
- **Made Ready for the next iteration:** REQ-009, REQ-015 (as five issues)
- **Verified:** REQ-012

## How good were our sizes?

The two search issues were sized medium and took about a week each: right. The renewal was sized medium and took most of the iteration, because the due date is worked out in three places; we now look for that kind of repetition before sizing. Keyboard access was sized large and was far larger; anything that touches "every page" is to be sized page by page.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
