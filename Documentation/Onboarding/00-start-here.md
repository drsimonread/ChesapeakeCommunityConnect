# Start Here: Onboarding

Welcome to the team. "Onboarding" is the work of getting a new member from their first day to their first useful contribution: the tools installed, the project running, the team's routine understood and a first piece of work under way. These guides are your onboarding. Work through them in order, from this page to guide 21, because each one assumes you have finished the ones before it. No prior technical experience is needed.

Think of joining a ship's crew. Nobody hands you the wheel on the first morning: you are shown your bunk, then the ropes, then the watch rota, and only then do you stand a watch. The guides follow the same order: your own equipment first, then the project, then the way the team works together.

The same guides appear in both team repositories, CDSpecCollab and ChesapeakeCommunityConnect. Where a step depends on which team you are on, the guide shows both choices and tells you which to pick.

## Which repository is yours?

| Repository | What the project does | Address you clone from |
|---|---|---|
| CDSpecCollab | Stores, shares and graphs the readings from a scientific instrument | `git@github.com:drsimonread/CDSpecCollab.git` |
| ChesapeakeCommunityConnect | Maps environmental work around the Chesapeake Bay, with a forum for each project, using Google Maps | `git@github.com:drsimonread/ChesapeakeCommunityConnect.git` |

If you are not sure which team you are on, ask your instructor before guide 10.

## The onboarding path

There are seven stages. Finish each stage before you start the next.

### Stage 1: Welcome

| Guide | What it does | Where you work |
|---|---|---|
| 00 Start here (this page) | Shows the path, the development environment and how to read the guides | Web browser |
| [01 How the team works](01-how-the-team-works.md) | Iterations, roles, issues, the requirements board and the tests: the shape of the work you are joining | Web browser |

### Stage 2: Your accounts and your laptop

| Guide | What it does | Where you work |
|---|---|---|
| [02 Apply for the GitHub Student Developer Pack](02-apply-for-github-student-developer-pack.md) | Gets your free student benefits, including Copilot | Web browser |
| [03 Install VS Code on Windows](03-install-vscode-windows.md) or [03 Install VS Code on macOS](03-install-vscode-macos.md) | Installs the editor; do only the one for your laptop | Your laptop |
| [04 Install the VS Code extensions](04-install-vscode-extensions.md) | Adds Remote Development, Python, Django and GitHub Copilot | Your laptop |

### Stage 3: Your VM

| Guide | What it does | Where you work |
|---|---|---|
| [05 Create your Google Cloud VM](05-create-your-vm.md) | Makes your SSH key, creates the VM, and stops and starts it | Your laptop and a web browser |
| [06 Use VS Code with your VM](06-use-vscode-with-your-vm.md) | Connects to the VM; folders, files, Python and Copilot | VS Code, connected to your VM |
| [07 Get started with Django](07-get-started-with-django.md) | Builds and runs a tiny Django site of your own, so that your team's larger one makes sense when you meet it | VS Code, connected to your VM |

### Stage 4: Git and the repository

| Guide | What it does | Where you work |
|---|---|---|
| [08 Install git on your VM](08-install-git-on-your-vm.md) | Installs and configures git | Your VM |
| [09 Connect git to GitHub](09-connect-git-to-github.md) | Lets your VM push to GitHub | Your VM and a web browser |
| [10 Clone your team repository](10-clone-your-team-repository.md) | Copies your team's project to the VM, raises your onboarding issue and makes your first branch | Your VM and a web browser |
| [11 Set up your `.env` file](11-set-up-your-env-file.md) | Gives the project the keys and passwords it needs to run, kept out of git | Your VM and a web browser |

### Stage 5: Run the project

| Guide | What it does | Where you work |
|---|---|---|
| [12 Run the project and its tests](12-run-the-project-and-its-tests.md) | Starts your team's site on your VM, runs its tests and reads the results | Your VM |

### Stage 6: The working routine

| Guide | What it does | Where you work |
|---|---|---|
| [13 Commit and push your changes](13-commit-and-push-your-changes.md) | Makes your first contribution (an improvement to these guides), records it and sends it to GitHub | Your VM |
| [14 Keep secrets out of git](14-keep-secrets-out-of-git.md) | Why the `.env` arrangement exists, how to add a secret to it, and what to do if one is committed | Your VM |
| [15 Practise a merge conflict](15-practise-a-merge-conflict.md) | Creates and resolves a conflict in a throwaway repository | Your VM and a web browser |
| [16 Merge your branch into development](16-merge-your-branch-into-development.md) | Shares your work with the team, and keeps your branch up to date | Your VM |
| [17 A typical development session](17-a-typical-development-session.md) | The routine for every session, from starting the VM to stopping it | Everywhere |

### Stage 7: Working in the team

| Guide | What it does | Where you work |
|---|---|---|
| [18 Take your first issue](18-take-your-first-issue.md) | Chooses an issue, follows it from the board to a merged branch, and hands it on if you must | Web browser and your VM |
| [19 Use the requirements board](19-use-the-requirements-board.md) | Reads and moves the cards that show how far each requirement has got, in GitHub Projects | Web browser |
| [20 Write a test](20-write-a-test.md) | Writes an acceptance test for a requirement and a unit test for your own code | Your VM |
| [21 Check your progress](21-check-your-progress.md) | Shows the record your instructor assesses: your commits, branches and issues | Your VM |

### The reference shelf

These are not steps on the path. Reach for them when you need them.

| Guide | When you need it |
|---|---|
| [Training resources](reference-training-resources.md) | Tutorials for HTML, CSS, JavaScript, Python, Django and git. Start them in your first week: the skill quizzes on these fall in the first iteration |
| [What to wear when you present](reference-business-casual-dress.md) | Before your first progress presentation. Business casual dress is required for every formal presentation and is part of your grade |
| [Fix repeated VS Code Server downloads](reference-fix-vscode-server-repeated-downloads.md) | Only if connecting to your VM never finishes |
| [AI use statement](reference-ai-use-statement.md) | Whenever you hand in work for which AI is allowed and must be disclosed (the syllabus says which). Copy it, fill it in and submit it with the work |

### The project's documents

The guides get you started. The documents you work from, and add to, are kept apart from the guides, each kind in its own folder of `Documentation`.

| Folder or document | What is in it | When you need it |
|---|---|---|
| [Software development flow](../software-development-flow.md) | The full account of how the teams work: iterations, roles, the two tracks, the board, testing and releases. Guide 01 is the short version | Whenever you want to know how a piece of the work fits the whole |
| [Requirements](../Requirements/) | The specification, [`srs.md`](../Requirements/srs.md); the guide to [finding, writing and checking requirements](../Requirements/requirements-guidelines.md); the [SRS guide](../Requirements/srs-guide.md) to the specification's format, with its [template](../Requirements/srs-template.md) and a [worked example](../Requirements/srs-example-authentication.md) | Whenever you read, write or change a requirement |
| [Testing](../Testing/) | The [acceptance test plan](../Testing/acceptance-test-plan.md) and the [notes on the unit tests](../Testing/unit-tests.md); the guide to [writing and running tests](../Testing/testing-guidelines.md); a template and an example of the plan and of the notes | Whenever you write a test or read a result |
| [Releases](../Releases/) | The notes for each release, with a [template](../Releases/release-notes-template.md) and an [example](../Releases/release-notes-example.md) | At each release (the project lead writes them) |
| [Issues](../Issues/) | The issue handover note: [the text to paste](../Issues/issue-handover-note-template.md) and an [example](../Issues/issue-handover-note-example.md) | When you raise an issue, or pass one on |
| [FAQ](../faq.md) | What the team has found out, so that nobody has to find it out twice | Before you ask, and after you learn |

The templates and examples for your bi-weekly reports are not here. They are on Blackboard, with the assignment that collects each report, so that a filled-in report can never be committed to this public repository by mistake.

The results of the tests are not documents to keep: each run writes them fresh, to `Tests/Results` on your VM, and git ignores that folder.

Start guide 02 as soon as you have read guide 01, even though nothing depends on it for a while: GitHub's student verification can take several days, and you can carry on with the other guides while you wait.

Guides 02 to 16 are done once (or, for guides 15 and 16, until they feel familiar). Guide 17 is the one you will come back to every session, and guides 18 to 21 are the ones you will come back to every iteration.

## When are you onboarded?

You have finished onboarding when all of these are true:

- VS Code on your laptop connects to your VM;
- your team's site runs on your VM, and its tests run;
- you have made a branch, committed to it, pushed it and merged it into `development`;
- you have resolved a merge conflict (on the practice repository);
- you can find your team's requirements board and say what each column means;
- you have taken an issue;
- `check-my-progress.py` shows your commits, at least two of them pushed in each week.

Nobody checks these off for you, and there is no deadline for the guides themselves. What your instructor does see is your record in the repository (guide 21), and what the first iteration asks of you is the skill quizzes and a first contribution. One of those quizzes is on these guides: guide 01, guide 14 and guides 16 to 21, the ones about how the team works.

## The development environment

You will do your development in an environment typical of industry. It will feel unfamiliar at first, and it is easy to be confused about what is happening where, so here is the lie of the land.

**The server.** Each of you works on your own cloud-based server: a "virtual machine" (VM) on Google Cloud Platform (GCP), which guide 05 shows you how to create. A VM keeps the environment in which the web applications are developed and run consistent. Developing on your own laptop leads to difficulties setting up the environment and keeping it consistent with your teammates' and with the environment the finished application will run in. The VM is where your edited files exist, where your clone of the git repository lives, and where the web application runs.

**Visual Studio Code.** Your development *interface* is Visual Studio Code (VS Code), used in a mode called "Remote Development". Once you are connected, every file you edit and every command you run is edited or run *on the server*; VS Code is only an interface, rather like a terminal, running on your laptop. To make this work, you connect to your VM each time you start a development session (guide 17).

You should also have limited access to the GitHub Copilot artificial intelligence through your GitHub account, which gives you some of the more popular AI coding systems at no charge. You reach it through VS Code, which, again, you should think of as simply an interface.

**git and GitHub.** git is a program that keeps track of the versions of the software. It lets you save your progress, much as you might in a game, and it lets other people work on the same program without interfering with your work (though any inconsistencies have to be resolved later). git keeps a complete copy of every version of the software on your server: the versions you are working on, and the versions everyone else is working on.

GitHub is the server where the definitive versions of the software are stored. You can look at them through its web interface, but you do not update files there. Changes you make on your VM appear on GitHub only once you have *committed* them and *pushed* them; until then, nobody (including your instructor) can see them. GitHub is also where the team keeps its list of work (the "issues") and its requirements board; guide 01 introduces both.

You work on a branch of your own, made from the repository's `development` branch. A branch is like a separate reality stream. When you have done your work, you *merge* your branch into `development`, which is merged into `main` for each release.

## How to read these guides

- **Bold text** is something you will see on screen: a button, a menu or a message. `Text like this` is something you type, or a file or folder name.
- After typing a command, press **Enter** (Windows) or **Return** (macOS) to run it. The guides say "press **Enter** or **Return**".
- When a guide shows what to expect, a lowercase `x` stands for digits that will differ on your machine; `git version 2.xx.x` means any version number in that shape is fine.
- **BEWARE:** at the start of a paragraph marks a trap: a step where something can be lost, cost you credits or be hard to undo, or a mistake that is easy to make and awkward to put right. Read every BEWARE paragraph before you carry out the step it belongs to, not after.
- **Notice that** points out a detail that is easy to miss; **Aside:** marks a tangent you can skip; **Critical Thinking** asks you to stop and think about why something works the way it does.
- Every guide opens by saying which stage it belongs to and what you will have when you finish it, and closes with **What to do next**, which names the guide that follows.
- **When something does not go as described** (an error message, a step whose result does not match what the guide says you should see, or a screen that looks different), look in the section headed **If something goes wrong** at the bottom of the same guide. Every guide has one. It lists the problems students actually run into, each with the message or symptom you will see and what to do about it. Look there before asking for help; if your problem is not listed, then ask, and tell your instructor exactly what you typed and what appeared.

BEWARE: your VM uses up your GCP Educational Credits for every hour it runs, whether or not you are using it, and those credits are the only way you pay for it; when they run out, your VM stops working. Stop it at the end of every session (guide 17 includes this; guide 05 shows how).

## What to do next

Read [01 How the team works](01-how-the-team-works.md).

---

*Prepared by Simon Read with help from Claude Fable 5.2 and Claude Opus 5.6, AI models made by Anthropic.*
