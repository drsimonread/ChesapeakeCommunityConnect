# Issue Handover Note: Example

## The issue

Title: `REQ-015 Keyboard access on the loans page`

**Requirement:** REQ-015, Every page works with the keyboard alone (criteria 1 and 2)
**Size:** medium, agreed with the project lead

### What to do

A member must be able to reach and use every control on the loans page with the Tab, Enter and Space keys alone, in an order that follows the page, and must always be able to see which control has the focus.

### Done when

- `test_req015_ac1_every_control_on_loans_page_takes_focus` and `test_req015_ac2_focus_is_visible_on_loans_page` pass (they are browser tests)
- `bash Tests/run-and-summarise.sh`, `bash Tests/run-unit-tests.sh` and `bash Tests/run-browser-tests.sh` end in `OK`, with no test failing that passed before
- manual check M-015-1 is done and recorded

## The handover note

Added as a comment by the first owner, whose name was then removed from the issue:

**Handing on.**
- **Where it stands:** the tab order now follows the page (fixed in `loans.html`). The "Renew" control still cannot take the focus.
- **Branch:** `47-linus`
- **What is left:** "Renew" is a `div` with a click handler; make it a `button`, then check the focus outline, which the style sheet removes.
- **Watch out for:** the same `div` pattern is on the reservations page, which is a separate issue.

The next owner made the branch `47-edsger` from `47-linus` and carried on.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
