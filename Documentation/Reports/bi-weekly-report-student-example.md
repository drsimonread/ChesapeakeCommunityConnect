# Bi-Weekly Report: Ada

**Team:** Shelfmark (the town library's lending site)
**Role this semester:** developer
**Iteration:** 2, 2027-02-01 to 2027-02-15

Hand this in through Blackboard on the Monday the iteration ends, and email a copy to your team's leads. Write it outside your team's repository and never commit it: the repository is public.

## What I worked on

| Issue | Size | Where it stands | What I did this iteration |
|---|---|---|---|
| #41 REQ-007 Renew a loan once | medium | merged | The "Renew" action moves the due date on three weeks, and a second renewal is refused (branch `41-ada`, merged on Thursday, Feb. 11). Refusing the renewal of a reserved book is not built: see "What is in my way". |
| #38 Loans page shows the wrong due date after midnight | small | merged | The page compared a date with a date and time. Fixed, with a test, and merged into `development` on Tuesday, Feb. 2. |

## What I will do next iteration

- Say on the loans page why a renewal was refused, which the librarian asked for at the review (to be raised as an issue at planning).
- Take one of the five keyboard-access issues that REQ-015 has been split into.

## What is in my way

Criterion 3 of REQ-007 says a "reserved" book cannot be renewed, but reservations (REQ-009) are not built. The requirements lead has split it off as REQ-019, so it no longer holds REQ-007 up.

## Handovers

None.

## Anything else the project lead should know

I was away on Friday, Feb. 12 (a conference). #41 was sized medium but took most of the iteration, because the due date is worked out in three places.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
