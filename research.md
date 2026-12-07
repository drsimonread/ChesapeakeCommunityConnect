# Research & Development Notes

## Notes on issue 111 about sign in emails
I got it to after you try to make an account it tells you it sent you an email. and you can't just sign in until verification is done. Did make an error when users try to sign up with an already existing email. Once button is clicked with viable email, the terminal will write an 'email' with a verification link. Once clicked the website says the account is verified waiting on admin. Then in the DJadmin, admin can accept an account and then user can sign in to website
## Safetly sharing keys
I have been working on changing keys that have been shared in the repo and finding a safe way to refer to them instead on just hard coding it. The API key should be good as all user will have a unique key and the API key used prior also didn't do anything to the code. I changed the Django Key and Simon said to make a Secrets in Github which I've done. This is some notes I have made when trying to figure out how to share this secret now. 
- GitHub Secrets allows sensitive values to be accessed by GitHub Actions workflows without hardcoding them into the repository but there is no command to then give this key out.
- we agreed to then have every user make their own django key and I added instruction on cccsetupinstructions.md

## SETTING UP API's FOR MAP PAGE
- Go to your google cloud, and click the 3 lines on the upper left corner
- Click APIs & Services, and click enable APIs & Services
- Search for and enable
   - Maps JavaScript API	
   - Places API	
   - Geocoding API
- Copy the key for API(should all be the same key)
- Open setting.py and update the GOOGLE_MAPS_API_KEY
- When commiting code make sure to git ignore setting.py to keep your API key private

## Running CCC Website Steps: (After installing everything, just C&P)

cd /home/shared_workspace/ChesapeakeCommunityConnect/cccSite

python3 -m venv .venv
source .venv/bin/activate

python3 manage.py makemigrations
python3 manage.py migrate
python3 manage.py runserver 8080

## Issue Investigation
- Investigated Issue #163 and found that it had already been resolved.
- Commented on GitHub noting it may be environment-specific.

## Environment Setup
- Rebuilt my development environment using terminal instead of VS Code.
- Resolved dependency and setup issues.

## Technical Exploration
- Researched APIs for better understanding of integration.
- Worked with team members to troubleshoot Google Maps issues.

## Outcome
- Successfully ran the Django development server locally.
- Contributed to debugging and collaboration efforts.

## Fixing the VS Code Server "Downloading..." Loop (Alternative Quick Fix)

**Symptom:** When connecting to the VM from VS Code, it gets stuck on "Downloading VS Code Server."

**Likely cause:** The VM's disk is full or nearly full, so VS Code can't finish installing its server files. Old server versions can pile up and use a lot of space.

### 1. Check disk space

Open a terminal on the VM. Since VS Code can't connect, use SSH from a terminal on your computer, or the SSH button for the VM in the Google Cloud console. You should see a prompt like `rchulvey@cosc-401-vm1:~$`.

```
df -h ~
```

Look at the `Use%` and `Avail` columns. If the disk is nearly full, continue.

### 2. Investigate

First, clear the downloaded package cache. This may free some space, but probably not enough on its own.

```
sudo apt clean
df -h ~
```

Next, see how much space VS Code Server is using:

```
du -xhd2 ~/.vscode-server 2>/dev/null | sort -h | tail -30
```

To look at the installed server versions specifically:

```
du -h --max-depth=2 ~/.vscode-server/cli/servers 2>/dev/null | sort -h | tail -30
```

Look for several folders beginning with `Stable-`. `Stable` is the regular release of VS Code, and the letters and numbers after it identify a specific server build. When VS Code updates, it can install a new server build without immediately removing the old ones, so several large old builds may be causing the problem.

### 3. Remove old server versions

1. Close all VS Code windows and disconnect any active VS Code connections to the VM.
2. Preview what will be deleted:
   ```
   ls -d ~/.vscode-server/cli/servers/Stable-*
   ```
3. Delete the old builds:
   ```
   rm -rf -- ~/.vscode-server/cli/servers/Stable-*
   ```
4. Check the space again:
   ```
   df -h ~
   ```

This only removes the server installs. It does not delete your project files or Git repository. VS Code downloads the version it needs the next time you connect.

### 4. Reconnect

Open VS Code on your computer and reconnect with Remote SSH. It will download and install the server version it needs. Run `df -h ~` again afterward if you want to confirm the space stays free.

### If it still doesn't work

If the disk is still nearly full, something else is using the space. See what is largest in your home folder:

```
du -xhd1 ~ 2>/dev/null | sort -h | tail -15
```