# Check Your Progress

**Onboarding stage 7 of 7: Working in the team.** When you finish this guide you will have seen the record of your own work that your instructor assesses, and finished onboarding.

Each iteration, your instructor reads the record you have left in your team's repository: your commits on every branch, whether they have reached `development`, and the issues you opened, closed, were assigned or commented on. The script `check-my-progress.py`, in the `Documentation/Onboarding` folder, beside these guides, shows you that same record, so you can check it at any time rather than finding out at the end of an iteration that something is missing.

Think of it as the bank statement for your work on the project. It lists what went in and when, and it flags anything that looks out of place; it does not say whether you spent wisely. Your instructor reads what the work is, not just how much of it there is, so a short list of solid, merged, well-described commits is worth more than a long one. Whether a piece of work was finished "on time" is never used in place of how difficult it actually was.

If anything does not go as this guide describes, look in **If something goes wrong** at the bottom of this page. **BEWARE:** marks a trap worth reading before you act; see [00 Start here](00-start-here.md) for what each marker means.

## Before you start

You need your team repository cloned on your VM ([10 Clone your team repository](10-clone-your-team-repository.md)), and VS Code connected to the VM ([06 Use VS Code with your VM](06-use-vscode-with-your-vm.md)). The script needs nothing installed beyond the Python and git already on your VM, and it changes nothing: it only reads your clone and GitHub.

## Step 1: Open a terminal in your repository

1. In VS Code, connected to your VM, open your team repository's folder.
2. Open a terminal with **Terminal**, **New Terminal**.

The terminal starts in the repository's top folder, which is where the script expects to be run.

## Step 2: Run the script for the last two weeks

1. Type the following, with your own GitHub username in place of `sread`, and press **Enter** or **Return**:

```
python3 Documentation/Onboarding/check-my-progress.py --login sread
```

2. Wait while it fetches every branch from GitHub and reads the issues; it takes a few seconds.

It shows the last 14 days, ending today. Your commits are found by the email addresses GitHub has recorded on your commits under that username, so you do not need to give one. (Without `--login`, it uses the email git has for whoever runs it, the one set in guide 08.)

## Step 3: Choose the dates of an iteration

To see one iteration, give its first and last dates, written year, month, day:

1. Type the following, with your username and the iteration's dates, and press **Enter** or **Return**:

```
python3 Documentation/Onboarding/check-my-progress.py --login sread --since 2027-02-01 --until 2027-02-14
```

Both dates are included. A commit counts on the day it was written, even if you pushed it later.

BEWARE: an iteration is two working weeks, so one with a recess in the middle covers three weeks on the calendar; give the script all three (for spring 2027, `--since 2027-03-01 --until 2027-03-21`). The script does not know about recesses, so under **Things to check** it reports the recess as a week with fewer than two commits pushed. Ignore that line: nothing is expected of you during a recess.

## Step 4: Read the report

The report has four parts.

- **Commits** lists each of your commits: its date, its short code, its message, whether it has reached `development`, how many files and lines it changed, and the branch it was made on. "Merge" marks the merges you made, such as bringing `development` into your branch.
- **Branches your work can be traced to** lists your branches, and flags any not named `issue_number-username` in lowercase.
- **Issues** lists the issues you opened and closed in those dates, every issue assigned to you (open or closed), and your comments on issues.
- **Things to check** lists anything that does not follow the team's routine (including commits that are not on GitHub yet, and any complete week in the dates with fewer than two commits pushed): commit messages that do not start with an issue number, work not yet merged into `development`, issues you opened with nobody assigned, and any pull requests.

Notice that the line counts include files you deleted or moved. Removing 30,000 lines of copied library files is useful work, but it is not 30,000 lines of effort, and nobody reads it as if it were.

## Step 5: Put right what you can

1. For each item under **Things to check**, look back at the guide it names.
2. If finished work has not reached `development`, merge it ([16 Merge your branch into development](16-merge-your-branch-into-development.md)).
3. If an issue you are working on is not assigned to you, assign it to yourself on GitHub.

You cannot change a commit message once it is pushed, so a missing issue number stays missing; start the next one with the number instead ([13 Commit and push your changes](13-commit-and-push-your-changes.md)).

## If something goes wrong

**`fatal: not a git repository`, then "Run this from inside your clone of the team repository".** The terminal is in the wrong folder. Type `cd` followed by a space and your repository's folder name (for example `cd ChesapeakeCommunityConnect`), press **Enter** or **Return**, and run the script again.

**`python3: can't open file 'Documentation/Onboarding/check-my-progress.py'`.** Your clone does not have the script yet. Bring in the latest `development` (guide 17, Step 5), or type `git checkout origin/development -- Documentation/Onboarding/check-my-progress.py` and press **Enter** or **Return** to copy just the script.

**"No commits by this author in these dates", but you know you made some.** Check that the dates are right, and that you pushed the commits (the script reads what is on GitHub, after fetching it). If both are right, your commits were made under a different email address: type `git log -3 --format="%ae"` on your branch to see it, then run the script again with `--author` and that address, for example `--author sread@smcm.edu`.

**"GitHub limits how often it answers without a sign-in".** GitHub answers only a few requests a minute from someone who has not signed in. Wait a few minutes and run the script again. The commits part of the report does not need GitHub's answers, so add `--no-fetch` and leave out `--login` if you only want to see your commits meanwhile.

**"Could not fetch from GitHub".** The VM could not reach GitHub, so the report shows your clone as it was when you last pulled. Check the VM's connection with `git fetch` and try again.

**A commit shows no branch.** Once work is merged into `development`, the branch it was made on is worked out from your merges, and a few merges do not name one. Nothing is wrong with the commit.

## What to do next

That is the end of the onboarding path. Check yourself against "When are you onboarded?" in [00 Start here](00-start-here.md), then read the [software development flow](reference-software-development-flow.md) in full: it will make more sense now than it would have on your first day.

Run this script at the end of each iteration, and whenever you want to check that a session's work has arrived. From here on, the guides you will keep open are [17 A typical development session](17-a-typical-development-session.md), [18 Take your first issue](18-take-your-first-issue.md) and [19 Use the requirements board](19-use-the-requirements-board.md).

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
