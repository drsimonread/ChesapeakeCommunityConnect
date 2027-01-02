# Shelfmark Release 0.1.0

**Released:** 2027-03-12
**Tag:** `v0.1.0`
**Project lead:** Grace

## What is new

The requirements built and verified since the last release, which the client is now asked to accept:

| Requirement | What a user can now do |
|---|---|
| REQ-007 Renew a loan once | Renew a book from the loans page; a second renewal is refused, and the page says why |
| REQ-009 Reserve a book that is on loan | Reserve a book and see your place in the queue |
| REQ-012 Search the catalogue by title | Search by title, including titles with apostrophes |
| REQ-018 Search the catalogue by author | Search by an author's surname |

## What is fixed

- The loans page showed the wrong due date after midnight (#38)
- One member could open another member's loans by changing the address (#36)

## Known problems

- A reserved book can still be renewed by the member who has it; REQ-019 will stop this in the next release (#58)
- Only the loans and search pages can be used with the keyboard alone; the other three pages follow (#61 to #63)

## To update a running copy

1. Type `git pull`.
2. Type `pip install -r requirements.txt`.
3. Type `python manage.py migrate` (this release adds the reservations table).
4. Restart the site.

## The numbers

- **Tests:** `Ran 97 tests ... OK (skipped=9, expected failures=8)`
- **Requirements:** 11 in this release, of 24 in the specification

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
