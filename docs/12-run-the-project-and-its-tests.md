# Run the Project and Its Tests

**Onboarding stage 5 of 7: Run the project.** When you finish this guide you will have your team's site running on your VM and showing in your laptop's browser, and you will have run its tests and read what they say. This is the moment the project stops being a folder of files and becomes a thing you can use.

In guide 07 you built a tiny Django site and ran it. Your team's site is the same kind of thing, grown large: a virtual environment holding its packages, a database, and a development server that you start, look at through a forwarded port and stop with **Ctrl+C**. The difference is that somebody has written a script to do the setting up, so most of this guide is one command and some waiting.

Think of a test drive. Before you change anything under the bonnet, you find out that the car starts, and you learn what the dashboard looks like when all is well, so that later you can tell when a warning light is new.

There are two team repositories, and this guide covers both. Where the steps differ, follow the ones for your team and ignore the others.

If anything does not go as this guide describes, look in **If something goes wrong** at the bottom of this page. **BEWARE:** marks a trap worth reading before you act; see [00 Start here](00-start-here.md) for what each marker means.

## Before you start

You need:

- Your team's repository cloned on your VM, with your onboarding branch checked out ([10 Clone your team repository](10-clone-your-team-repository.md)).
- Your `.env` file ([11 Set up your `.env` file](11-set-up-your-env-file.md)).
- VS Code connected to your VM, with your repository's folder open and the terminal open in it (**Ctrl+`**).

BEWARE: a running VM uses up your GCP Educational Credits by the hour. Stop it when you have finished ([05 Create your Google Cloud VM](05-create-your-vm.md), Part 6).

## Part 1: Set the project up (once)

### If your team is ChesapeakeCommunityConnect

1. In the terminal, type `cd ~/ChesapeakeCommunityConnect` and press **Enter** or **Return**.
2. Type `bash setup.sh` and press **Enter** or **Return**.
3. If it asks for your password, type it and press **Enter** or **Return**. (It installs some system packages, which needs administrator rights.)
4. Wait for the prompt to come back. The script installs what the site needs, makes a virtual environment in `cccSite/.venv`, installs the Python packages into it and prepares the database. It takes a few minutes the first time.
5. Read the last few lines. If the script stopped with an error, look in **If something goes wrong**.

### If your team is CDSpecCollab

CDSpecCollab needs two things on your VM that its script checks for but does not install: Python 3.10.22 (managed by a tool called `pyenv`) and a PostgreSQL database.

1. In the terminal, type `cd ~/CDSpecCollab` and press **Enter** or **Return**.
2. Type `bash start.sh` and press **Enter** or **Return**.
3. Read what it prints, and continue to match:
   - If it ends with `Starting development server at http://0.0.0.0:8000/`, everything it needs is there. Go to Part 2, Step 3.
   - If it stops with `pyenv is not installed`, `Python 3.10.22 is required` or an error naming the database, your VM lacks one of the two things above. Continue with step 4.
4. Ask your release manager (or, if you are the first on your team, your instructor) to set up `pyenv`, Python 3.10.22 and PostgreSQL on your VM with you.
5. When the database exists, go back to [11 Set up your `.env` file](11-set-up-your-env-file.md), Part 1, Step 4 and put its password in your `.env`.
6. Run `bash start.sh` again.

Notice that step 4 is a person, not a command. This part of CDSpecCollab's set-up has not been written down as steps that are known to work on a fresh VM. If you are the one who works it out, write down exactly what you typed: turning those notes into a script and a guide is real, wanted work, and a good first issue (guide 18).

## Part 2: Start the site and look at it

1. Start the development server for your team:
   - ChesapeakeCommunityConnect: type `bash runserver.sh` and press **Enter** or **Return** (in `~/ChesapeakeCommunityConnect`). It serves the site on port 8080.
   - CDSpecCollab: type `bash start.sh` and press **Enter** or **Return** (in `~/CDSpecCollab`). It serves the site on port 8000.
2. Wait for a line beginning `Starting development server at`.
3. A message should appear in the bottom-right corner of VS Code saying that your application on that port is available. Click **Open in Browser**.
4. Your team's home page should appear in your laptop's browser.
5. Spend ten minutes using the site as a visitor would. Follow every link in the menu. Notice what works, what is missing and what looks unfinished: you are seeing the project as the client sees it.
6. Go back to the VS Code terminal and press **Ctrl+C** to stop the server.

As in guide 07, the site is running on the VM, and VS Code "forwards the port" so that your laptop's browser can reach it. If no message appears, open the **Ports** tab beside the terminal, click **Forward a Port** and type the port number (8080 or 8000).

Critical Thinking: you found some things that do not work. How would you find out whether each is a fault, a feature nobody has built yet, or something the client never asked for? Hold on to the question; Part 3 and guide 19 answer it.

## Part 3: Run the tests

Your repository has two sets of tests ([01 How the team works](01-how-the-team-works.md) introduced them). "Acceptance tests" check that the site does what each requirement says; they live in `Tests/`. "Unit tests" check small pieces of the code on their own; they live beside the code, in each app.

BEWARE (CDSpecCollab): the tests make a database of their own beside the real one, so PostgreSQL must be running. Neither set of tests touches the site's real data.

### Step 1: Run the acceptance tests

1. Type `cd` followed by a space and your repository's folder (`~/ChesapeakeCommunityConnect` or `~/CDSpecCollab`), and press **Enter** or **Return**.
2. Type `bash Tests/run-and-summarise.sh` and press **Enter** or **Return**.
3. Wait. Django prints a line of dots and letters while the tests run, then a table.

### Step 2: Read the table

There is one row for each requirement, and a column for each way a test can end.

| Column | What it means | Is it a problem? |
|---|---|---|
| Passed | The site does what the criterion says | No |
| Failed | The site does something else | Yes: something that worked is broken |
| Error | The test could not finish | Yes |
| Not yet built | The test is for a feature nobody has built; it fails, as expected | No: this is the list of work still to do |
| Built early | A test marked "not yet built" now passes | Yes, a small one: the mark should come off |
| Skipped | The criterion is checked by hand or in a browser | No |

1. Find the last line of the table, **All**.
2. Find the line under it, `Result:`. It says `OK` when nothing has failed.
3. Write the totals down, or leave the terminal open. They are your "before" picture: after any change you make, the Passed column must not have gone down.

Notice how many tests are "not yet built". That column answers part of the question from Part 2: a feature with a test marked "not yet built" is known, wanted and waiting for someone. It could be you.

### Step 3: Run the unit tests

1. Type `bash Tests/run-unit-tests.sh` and press **Enter** or **Return**.
2. Read the table. This one has a row for each app (each part of the site's code).

It may well say `NOT OK`. Some of the unit tests you have inherited are themselves broken, and putting them right is work the team has still to do. What matters to you is the same as before: note the totals now, so that you can tell later whether a change of yours made them worse.

### Step 4: Run a few tests, not all of them

Running everything takes a while. To run less, use the plain script and add `-k` and part of a name:

| To run | Type |
|---|---|
| Every acceptance test, without the table | `bash Tests/run-tests.sh` |
| The tests for one requirement (REQ-012) | `bash Tests/run-tests.sh -k Req012` |
| The tests in one directory | `bash Tests/run-tests.sh -k Accounts` |

`Tests/readme.md` has the full list, and says how to run the tests that drive a real browser.

## If something goes wrong

**`bash: setup.sh: No such file or directory`** (or the same for `start.sh` or `runserver.sh`). You are not in the top folder of your repository. Type `cd ~/ChesapeakeCommunityConnect` or `cd ~/CDSpecCollab` and try again.

**`Virtual environment not found. Run bash setup.sh first.`** (ChesapeakeCommunityConnect.) Part 1 has not been done, or did not finish. Run `bash setup.sh` and read its last lines.

**`DJANGO_SECRET_KEY is not set`.** Django has not found your key. Go back to [11 Set up your `.env` file](11-set-up-your-env-file.md), Part 1, and check that `.env` is in the same folder as `manage.py` and has your key on the `DJANGO_SECRET_KEY=` line.

**The browser shows "This site can't be reached".** Check that the server is still running in the terminal, then look in the **Ports** tab for the port (8080 or 8000). If it is not listed, click **Forward a Port** and type it.

**`Error: That port is already in use.`** A server is still running in another terminal. Find that terminal and press **Ctrl+C** in it.

**The tests stop with `connection to server ... failed: Connection refused`.** (CDSpecCollab.) PostgreSQL is not running. Type `sudo service postgresql start`, press **Enter** or **Return**, and run the tests again.

**The tests stop with `ModuleNotFoundError`.** The project's packages are not installed in its virtual environment. Do Part 1 again.

**The site shows a page of error text instead of your home page.** Read its first two lines, which name the error. Then ask at the next stand-up: tell your team exactly what you typed and what appeared.

## What to do next

You have seen the project run and you know what its tests say today. Now make your first change to the repository and record it: [13 Commit and push your changes](13-commit-and-push-your-changes.md).

## Sources

- `Tests/readme.md`, in your repository: how the tests are arranged and how to read their results
- [Testing in Django (Django documentation)](https://docs.djangoproject.com/en/stable/topics/testing/)

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
