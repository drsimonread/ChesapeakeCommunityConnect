# Contributing to Chesapeake Community Connect

## Working on an issue

Create a separate branch for each issue, starting from the latest development branch.

    git switch development
    git pull origin development
    git switch -c yourname-issue-number

## Saving your changes

Review your changes with `git status` and `git diff`. Stage only files related to your issue:

    git add path/to/changed-file

Commit with a clear message:

    git commit -m "Describe your changes"

## Pushing your branch

    git push -u origin yourname-issue-number

## Merging changes

Follow the project team's agreed review and merge process. When a pull request is required, target `development` and reference the issue number (for example, `Closes #159`).

Do not commit directly to `main` or `development` unless authorized.
