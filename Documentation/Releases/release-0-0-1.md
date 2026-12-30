# Chesapeake Community Connect Release 0.0.1

**Released:** Dec. 30, 2026
**Tag:** `v0.0.1`
**Released by:** the instructor. (From here on, the team's project lead makes the releases.)

## What is new

This is the first numbered release. It brings `main` level with `development`, so that the released code, its documentation and its tests agree with one another. No requirement has yet been through the requirements board to Verified and Accepted, so there is no table of accepted requirements; the next release will have one.

Since `main` last changed:

- The project is set up with `bash setup.sh` and started with `bash start.sh`, the same two scripts as the course's other project.
- It runs on Python 3.15 and Django 6.1.4, with MariaDB as its database in development as on the finished site.
- Signing in uses the `users.User` model, with django-allauth and django-axes, by username or email address.
- Every secret is read from `.env`; none is in the files of this release.
- The specification (`Documentation/Requirements/srs.md`), a test for each requirement (`Tests`), the test plans (`Documentation/Testing`) and the onboarding guides (`Documentation/Onboarding`) are part of the release.

## What is fixed

Nothing is claimed as fixed in this release: it sets a starting point to measure later releases from.

## Known problems

- One unit test ends in an error: `test_map_post_submission_saves_geo_result`, in `mapViewer`.
- 48 acceptance tests are for requirements that nobody has built yet, and the faults found while the tests were written are raised as issues in this repository.
- `qa/run_all.sh` still asks for a SQLite database, which the project no longer uses; it needs its owner's attention before it is run again.
- `CCCSetupInstructions.md` and the documents in `Documentation/Privacy` still describe SQLite.
- This release has been set up and tested in a test workspace only, not on a team member's VM.

## To update a running copy

1. Type `git checkout main`.
2. Type `git pull`.
3. In the top folder of the repository, type `bash setup.sh`.
4. Type `bash start.sh`.
5. Make your accounts again: the database starts empty.

## The numbers

- **Acceptance tests:** 217 run: 113 passed, none failed, 48 for requirements not yet built, 56 checked by hand or in a browser (`bash Tests/run-and-summarise.sh`).
- **Unit tests:** 182 run, 181 passed, 1 error (`bash Tests/run-unit-tests.sh`).
- **Requirements:** none accepted yet, of 52 in the specification.

## Acknowledgement

This release and these notes were prepared with the assistance of Claude Fable 5.2, an AI model made by Anthropic.
