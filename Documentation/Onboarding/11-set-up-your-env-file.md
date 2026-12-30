# Set Up Your `.env` File

**Onboarding stage 4 of 7: Git and the repository.** When you finish this guide you will have a `.env` file on your VM holding the keys and passwords your team's site needs, which is the last thing missing before the site will run.

Your team's web application needs a few "secrets" before it will run: the key Django signs its cookies with, a database password, a Google Maps key. None of them is written in the code, because both team repositories are public. Instead, each of you keeps them in a file called `.env` on your own VM, which git ignores, and Django reads them from there when it starts. In this guide we create your `.env`, make your own Django key, get a Google Maps key (your own, or your team's shared one) and see how password reset email works without any password at all. No prior technical experience is needed.

Think of a hotel. The building's plans (the code) say that room 12 has a lock; the key to room 12 is handed to you at the desk and never drawn on the plans. `.env.example`, which is in the repository, is the list of locks; `.env`, which is not, is your key ring.

If anything does not go as this guide describes, look in **If something goes wrong** at the bottom of this page. **BEWARE:** marks a trap worth reading before you act; see [00 Start here](00-start-here.md) for what each marker means.

## Before you start

You need:

- Your team repository cloned on your VM, with VS Code connected to it ([10 Clone your team repository](10-clone-your-team-repository.md)).
- For Part 2 (ChesapeakeCommunityConnect only): the Google account and Google Cloud project you made in [05 Create your Google Cloud VM](05-create-your-vm.md).

Which parts you need:

| Part | ChesapeakeCommunityConnect | CDSpecCollab |
|---|---|---|
| 1: Create your `.env` | Yes | Yes |
| 2: Get a Google Maps key | Yes | No (the project has no maps) |
| 3: Email for password reset messages | Read it; nothing to set up | Read it; nothing to set up |
| 4: The rules | Yes | Yes |

## Part 1: Create your `.env`

### Step 1: Go to the folder that holds `manage.py`

`.env` lives beside `manage.py`, because that is where Django looks for it.

1. In VS Code, connected to your VM, open a terminal (**Terminal**, then **New Terminal**).
2. Type the line for your team and press **Enter** or **Return**:
   - ChesapeakeCommunityConnect: `cd ~/ChesapeakeCommunityConnect/cccSite`
   - CDSpecCollab: `cd ~/CDSpecCollab/cd_spec_viewer_web`
3. Type `ls -a` and press **Enter** or **Return**.
4. Check that the list includes `manage.py` and `.env.example`.

Notice that `.env.example` begins with a dot, so it is "hidden": plain `ls` does not show it, which is why we type `ls -a`.

### Step 2: Copy the example file

1. Look at the list from Step 1. If it already shows a file called exactly `.env`, skip to Step 3. (`setup.sh`, which guide 12 runs, makes one for you if you have none, and keeps yours if you have.)
2. Type `cp .env.example .env` and press **Enter** or **Return**.
3. Type `ls -a` again and check that `.env` is now listed.

### Step 3: Make your own Django secret key

Django uses its "secret key" to sign cookies and password reset links. Each of you makes your own; nobody else needs it.

1. Type the following and press **Enter** or **Return**:

   ```
   python3 -c "import secrets; print(secrets.token_urlsafe(50))"
   ```

2. A line of about 67 random characters appears. Select it and copy it.
3. In the VS Code Explorer, open `.env` (in the folder from Step 1).
4. Find the line beginning `DJANGO_SECRET_KEY=`.
5. Replace everything after the equals sign with the line you copied, with no spaces and no quotation marks.
6. Save the file.

A `.env` made by `setup.sh` already has a key of its own on that line; you may leave it.

### Step 4: Leave the database alone

There is nothing for you to set for the database. Both projects keep their data in MariaDB, a database server that runs on your VM, and the finished site uses MariaDB too; developing on the same database means that what works on your VM works there. When you run `setup.sh` in guide 12, it installs MariaDB, makes the project's database and a user for Django to sign in as, chooses that user's password and writes all of it at the end of your `.env` (the lines begin `MARIADB_`).

BEWARE: do not edit the `MARIADB_` lines once they are there. The password on them is the only copy; change it and Django can no longer open its database.

### Step 5: Check that git cannot see your `.env`

1. In the terminal, type `git check-ignore -v .env` and press **Enter** or **Return**.
2. You should see a line naming `.gitignore` and ending in `.env`. That is git confirming it will ignore the file.
3. Type `git status` and press **Enter** or **Return**.
4. Check that `.env` is **not** listed anywhere.

BEWARE: if `git status` lists `.env`, stop, and do not commit anything. Tell your instructor. Never type a real key or password into `.env.example`, `settings.py` or any other file that git tracks: `.env` is the only place for them.

### Step 6: Know what happens next

You do not start the site in this guide; [12 Run the project and its tests](12-run-the-project-and-its-tests.md) does that, and it is where you find out whether your `.env` is right. If Django stops there with `DJANGO_SECRET_KEY is not set`, it has not found your key; come back to **If something goes wrong** on this page.

## Part 2: Get a Google Maps key (ChesapeakeCommunityConnect)

The maps and the address lookup are Google services, and Google wants a key with every request so that it knows whose project is asking. Without one the site still runs, but shows no maps and cannot look up addresses.

There are two ways to get a key. Simon says: make your own (Option A). If a key of your own leaks, only your key has to be replaced, and nobody else's work stops; a shared key that leaks stops the whole team until it is replaced. Use the team key (Option B) only if you cannot make your own.

### Option A: Make your own key

#### Step 7: Switch on the three services

1. In a web browser, go to `https://console.cloud.google.com` and sign in with the Google account you used in guide 05.
2. At the top of the page, check that the project selector shows your own project (the one holding your VM). If not, click it and choose your project.
3. Open the menu (three horizontal lines, top-left), choose **APIs & Services**, then **Library**.
4. In the search box, type `Maps JavaScript API` and press **Enter** or **Return**.
5. Click **Maps JavaScript API** in the results, then click **Enable**.
6. Go back to the **Library** and do the same for **Geocoding API**.
7. Go back to the **Library** and do the same for **Places API**. (If the Library lists both **Places API** and **Places API (New)**, enable both.)

BEWARE: if Google asks for a credit or debit card, or offers a "free trial", stop. Your project should already be linked to your GCP Educational Credits (guide 05, Step 6); a page asking for a card means the wrong project or the wrong Google account is selected.

#### Step 8: Create the key

1. Open the menu, choose **Google Maps Platform**, then **Keys & Credentials**.
2. Click **Create credentials**, then **API key**.
3. If a panel asks which APIs the key may use, select **Maps JavaScript API**, **Geocoding API** and **Places API**, and click **Create**.
4. Your new key appears: about 39 characters beginning `AIza`. Click the copy icon beside it.

#### Step 9: Restrict the key

A restricted key is worth much less to anyone who finds it.

1. On the **Keys & Credentials** page, click the name of your new key.
2. In the **Name** box, type `ccc-dev-` followed by your GitHub username, so that you can tell later what the key is for.
3. Under **API restrictions**, choose **Restrict key**.
4. In the list, tick **Maps JavaScript API**, **Geocoding API** and **Places API** (and **Places API (New)** if you enabled it), and nothing else.
5. Under **Application restrictions**, leave **None** selected.
6. Click **Save**.

Notice that we leave the application restriction off. The site uses the one key in two places: in the browser, to draw the map, and on your VM, to look up addresses. Google allows only one kind of application restriction per key, so restricting it to web pages would break the address lookup. That is acceptable for a development key that only you hold; a released site would use separate, tighter keys.

#### Step 10: Put the key in your `.env`

1. In VS Code, open `cccSite/.env`.
2. Find the line beginning `GOOGLE_API_KEY=`.
3. Replace everything after the equals sign with your key, with no spaces and no quotation marks.
4. Save the file.

You see the map for the first time in [12 Run the project and its tests](12-run-the-project-and-its-tests.md), Part 2, once the site is running. If you change the key later while the site is running, stop the server with **Ctrl+C** and start it again with `bash start.sh`: Django reads `.env` only when it starts.

Notice that Maps use is charged to the same project as your VM. Google allows each project some free use every month, and one developer's testing normally stays inside it; anything beyond that comes out of your educational credits.

### Option B: Use your team's shared key

One teammate (the "key keeper") holds a key for the whole team. Your instructor can tell you who it is.

#### Step 11: Ask for the team key

1. Ask the key keeper for the key in person, or by a direct message to them alone.
2. When they send it, copy it straight into your `.env` (Step 10).
3. Delete the message that carried it.

BEWARE: never ask for, or send, a key in a GitHub issue, a commit message, a README or a group chat. Issues on a public repository are as public as the code, and scanners copy keys from them within minutes.

#### Step 12: If you are the key keeper

1. Make the key as in Steps 7 to 9, in your own project, and name it `ccc-team-` followed by the semester (for example `ccc-team-2027-spring`).
2. Keep a private note of who you have given it to.
3. Hand it out only as Step 11 describes.
4. When someone leaves the team, or the key may have leaked, delete it (**Keys & Credentials**, the three dots beside the key, **Delete API key**), make a new one, and send the new one to everyone on your note.

## Part 3: Email for password reset messages

Both sites send email: a link when someone has forgotten their password, and (on CDSpecCollab) a message to confirm a new account's address.

### On your VM: nothing to set up

With no email settings in `.env`, Django does not send anything. It prints each message in the terminal where the development server is running, which is all you need to test with.

To follow a password reset link while developing:

1. On the site, ask for a password reset for one of your test accounts.
2. Look in the terminal running the development server. The whole message is printed there, starting with lines such as `Subject:` and `To:`.
3. Find the line in it that begins `http` and copy it.
4. Paste it into your browser's address bar and press **Enter** or **Return**.

### Why there is no email password to ask for

Neither project has an email account that a program can sign in to. CDSpecCollab's account is a "federated" Google account: you sign in to it through the College's own sign-in page, and Google holds no password for it. That is good for security, but it means a program cannot sign in to it with a user name and a password, so there is nothing to put in `.env`, and nothing for anyone to give you.

Obviously, then, real email cannot be sent from your VM. Sending real messages from the released site is arranged by your instructor with the Office of Information Technology; it is not something you set up, and you do not need it to develop or test.

BEWARE: if you find an email address with a password, or a "token", written in an old document, an old branch or a teammate's notes, do not use it and do not copy it anywhere. Tell your instructor where you found it.

Notice that the lines beginning `# EMAIL_` in `.env.example` stay commented out (each starts with `#`). They are there for the day the site is given a mail service that does take a user name and password; leave them alone on your VM.

## Part 4: The rules

- **`.env` never goes into git.** `.env.example` does, with names and dummy values only.
- **One secret, one line, one place.** If the code needs a new secret, read it in `settings.py` by name (`os.getenv("ITS_NAME", "")`), add the name to `.env.example` with a dummy value, and tell your team to add the real value to their own `.env`. [14 Keep secrets out of git](14-keep-secrets-out-of-git.md) explains how this works.
- **Secrets travel in person or by direct message,** never through GitHub.
- **If a secret is committed, it is burnt.** Removing it from the file does not remove it from the history. Tell your instructor straight away and follow guide 14, Part 5: the secret is revoked first, and tidied up second.

## If something goes wrong

**Django stops with `DJANGO_SECRET_KEY is not set`.** Django cannot find your key. Check that `.env` is in the same folder as `manage.py` (Step 1), that it is called exactly `.env` (not `.env.txt` or `env`), and that the `DJANGO_SECRET_KEY=` line has your key after the equals sign, not the words `your_django_secret_key_here`.

**`cp: cannot stat '.env.example'`.** You are in the wrong folder, or your branch is out of date. Repeat Step 1; if `.env.example` is still missing, bring your branch up to date with `development` ([16 Merge your branch into development](16-merge-your-branch-into-development.md)).

**`ModuleNotFoundError: No module named 'dotenv'`.** The package that reads `.env` is not installed in the project's virtual environment. Run `bash setup.sh` in the top folder of your repository (guide 12, Part 1), which installs the project's packages.

**`Missing or empty MariaDB settings` when the site starts.** Your `.env` has no `MARIADB_` lines yet, because the database has not been set up on your VM. Run `bash setup.sh` (guide 12), which makes the database and writes them.

**The site runs but shows no map, or says address lookup is unavailable.** `GOOGLE_API_KEY` is missing, or Django has not read it yet. Check the line in `.env` (Step 10), then stop and restart the development server.

**The map shows "This page can't load Google Maps correctly", or "For development purposes only".** Google refused the key. In the Google Cloud console, check that all three services are enabled (Step 7), that the key's **API restrictions** list them (Step 9), and that the project is linked to your educational credits (guide 05, Step 6). A change can take a few minutes to take effect.

**No password reset message appears in the terminal.** Check that the lines beginning `EMAIL_` in `.env` still start with `#`; while they do, Django prints messages instead of sending them. Check too that the address you typed belongs to an account on your copy of the site: Django sends nothing for an address it does not know.

**`SMTPAuthenticationError`, or another error mentioning `smtp`.** Your `.env` has email settings switched on. Put a `#` at the start of every line beginning `EMAIL_`, save, and restart the server; messages are then printed in the terminal again.

**GitHub refuses my push, mentioning "push protection" or a secret.** A key is in one of your commits. Do not bypass the warning. Tell your instructor, and follow guide 14, Part 5.

## What to do next

Everything the site needs is now in place. Start it, and run its tests: [12 Run the project and its tests](12-run-the-project-and-its-tests.md).

Guide 14 comes back to secrets once you can commit: why this arrangement exists, how to add a new secret to it, and what to do if one is ever committed.

## Sources

- [Deployment checklist: SECRET_KEY (Django documentation)](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/#secret-key)
- [Sending email: the console backend (Django documentation)](https://docs.djangoproject.com/en/stable/topics/email/#console-backend)
- [python-dotenv (Python Package Index)](https://pypi.org/project/python-dotenv/)
- [Set up the Maps JavaScript API: API keys (Google Maps Platform documentation)](https://developers.google.com/maps/documentation/javascript/get-api-key)
- [API security best practices (Google Maps Platform documentation)](https://developers.google.com/maps/api-security-best-practices)

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
