# Project Lead's Bi-Weekly Report

**Team:** Shelfmark (the town library's lending site)
**Project lead:** Grace
**Iteration:** 2, 2027-02-01 to 2027-02-15

Hand this in through Blackboard on the Monday the iteration ends. It goes to the instructor only: it names people, so it is not emailed round the team and is never committed to the repository.

## The state of `development`

- **Does it run?** Yes. It was broken for about two hours on Tuesday, Feb. 2 by a missing migration; the developer who merged it fixed it the same afternoon.
- **The tests:** `Ran 68 tests ... OK (skipped=9, expected failures=13)`
- **Secure?** One thing, dealt with. A branch pushed on Wednesday, Feb. 3 had a Google Maps key in a settings file. The branch was never merged, but a pushed key is public, so I told the instructor the same day, and the key was revoked and replaced that afternoon (onboarding guide 14, Part 5). The new key is in `.env`, and the settings file now reads it from there.

## How the iteration's goals turned out

| Goal | Issues | How it turned out |
|---|---|---|
| REQ-007 Renew a loan once | #41 | Partly met. A first renewal works and a second is refused; refusing a reserved book depends on reservations, which are not built. |
| REQ-012 Search the catalogue by title | #44, #45 | Met. Both issues are merged, and the requirement was Verified on 2027-02-11. |
| REQ-015 Every page works with the keyboard alone | #47 | Not met. See "Stalls". |

## Stalls

| Issue | Owner | Last commit | What I did |
|---|---|---|---|
| #47 Keyboard access on the loans page | Linus | 2027-02-01 | Spoke to him on Wednesday, Feb. 3. He made a start on the day of planning, had two examinations that week and had not been back to it. We agreed he would hand it on (see below). |
| #49 Release notes script | Barbara | 2027-02-08 | Taken on Monday, Feb. 1, with no commits in the first week. She had said she would start on the 8th, and did; it was merged on the 12th. No action needed. |

## Releases

None this iteration. The next is planned for the end of Iteration 3.

## Changes of plan

- #47 moved from Linus to Edsger on Thursday, Feb. 4.
- REQ-015 as a whole goes back to Ready for Iteration 3, as five issues, one for each page; the loans page was the only part started in this one, and it is not finished.
- The requirements lead split REQ-007, so that criterion 3 (reserved books) waits for REQ-009 as REQ-019.

## Handovers

#47, from Linus to Edsger. The note says the tab order is fixed in the template but the "Renew" control is still a `div` and cannot take focus; work is on branch `47-linus`.

## What I need from the instructor

Nothing now. (In the first week I asked whether REQ-007 could be Verified without criterion 3; the split into REQ-019 settled it.)

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
