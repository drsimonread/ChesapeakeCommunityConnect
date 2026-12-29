#!/usr/bin/env python3
"""Show your own contribution to this team repository over a range of dates.

This prints the same evidence your instructor reads for each iteration's
contribution report: your commits on every branch, whether each one has
reached `development`, the branches you worked on, and the issues you
opened, closed, were assigned or commented on. Nothing is changed in the
repository or on GitHub.

Run it from inside your clone of the team repository, on your VM:

    python3 Documentation/Onboarding/check-my-progress.py --login YOUR-GITHUB-USERNAME

Add --since and --until (YYYY-MM-DD) for a particular iteration; by
default it shows the last 14 days. See guide 21 for the details.

Prepared by Simon Read with help from Claude Opus 5.5, an AI model made by Anthropic.
"""

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

INTEGRATION_BRANCH = "origin/development"
ISSUE_PREFIX = re.compile(r"^#\d+")
BRANCH_NAME_RULE = re.compile(r"^[0-9]+-[a-z0-9-]+$")
# the team's expectation: at least this many commits pushed in every week
EXPECTED_COMMITS_EACH_WEEK = 2


SHARED_BRANCHES = ("development", "main", "master")


def working_branch_named_in(merge_subject):
    """Return the working branch a merge commit's subject names, or '' if it names none."""
    found = re.search(r"Merge (?:remote-tracking )?branch '(?:origin/)?([^']+)'(?: of \S+)?(?: into (\S+))?",
                      merge_subject)
    if found is not None:
        for name in (found.group(1), found.group(2)):
            if name and name.replace("origin/", "", 1) not in SHARED_BRANCHES:
                return name.replace("origin/", "", 1)
        return ""
    found = re.search(r"Merge pull request #\d+ from [^/\s]+/(\S+)", merge_subject)
    if found is not None and found.group(1) not in SHARED_BRANCHES:
        return found.group(1)
    return ""


class Commit:
    """One commit, with the facts the contribution report looks at."""

    def __init__(self, sha, author_date, subject, parent_count):
        self.sha = sha
        self.author_date = author_date
        self.subject = subject
        self.parent_count = parent_count
        self.lines_added = 0
        self.lines_removed = 0
        self.files_changed = 0
        self.branches = []
        self.in_development = False
        self.on_github = False

    def is_merge(self):
        return self.parent_count > 1

    def names_an_issue(self):
        return ISSUE_PREFIX.match(self.subject) is not None


class Repository:
    """The local clone, read through git."""

    def __init__(self):
        self.top = self.git("rev-parse", "--show-toplevel").strip()

    def git(self, *arguments):
        completed = subprocess.run(["git", *arguments], capture_output=True, text=True)
        if completed.returncode != 0:
            raise RuntimeError("git " + " ".join(arguments) + " failed:\n" + completed.stderr.strip())
        return completed.stdout

    def fetch(self):
        """Fetch every branch on GitHub, not just the ones this clone tracks.

        A clone made with --single-branch (or by some tools) fetches only one
        branch, so work on branches not yet merged into development would be
        missed. Naming every branch explicitly fetches them all."""
        self.git("fetch", "origin", "--prune", "--quiet", "+refs/heads/*:refs/remotes/origin/*")

    def tracks_every_branch(self):
        try:
            refspecs = self.git("config", "--get-all", "remote.origin.fetch").split()
        except RuntimeError:
            return False
        return "+refs/heads/*:refs/remotes/origin/*" in refspecs

    def default_author(self):
        try:
            return self.git("config", "user.email").strip()
        except RuntimeError:
            return ""

    def github_name(self):
        """Return 'owner/name' from the origin remote, or '' if it is not on GitHub."""
        try:
            url = self.git("remote", "get-url", "origin").strip()
        except RuntimeError:
            return ""
        found = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(\.git)?$", url)
        if found is None:
            return ""
        return found.group(1) + "/" + found.group(2)

    def has_branch(self, name):
        try:
            self.git("rev-parse", "--verify", "--quiet", name)
            return True
        except RuntimeError:
            return False

    def commits_by(self, authors, since, until):
        """Commits on every branch by any of these authors, with author dates from since to until inclusive."""
        separator = "\x1e"
        output = self.git("log", "--all", *["--author=" + author for author in authors], "--numstat", "--date=short",
                          "--format=" + separator + "%H%x09%ad%x09%P%x09%s")
        commits = []
        for record in output.split(separator):
            record = record.strip("\n")
            if not record:
                continue
            lines = record.split("\n")
            sha, author_date, parents, subject = lines[0].split("\t", 3)
            if author_date < since or author_date > until:
                continue
            commit = Commit(sha, author_date, subject, len(parents.split()))
            for stat_line in lines[1:]:
                columns = stat_line.split("\t")
                if len(columns) != 3:
                    continue
                commit.files_changed += 1
                if columns[0].isdigit():
                    commit.lines_added += int(columns[0])
                if columns[1].isdigit():
                    commit.lines_removed += int(columns[1])
            commits.append(commit)
        commits.sort(key=lambda each: (each.author_date, each.sha))
        return commits

    def describe(self, commit, development_exists, authors):
        """Find whether the commit has reached development, and the branch it was made on.

        Once a commit is in development, every branch that later merges development
        contains it too, so for those commits the branch is read from the first merge
        you made after it, on the way to development, that names a working branch (students merge
        their own branches), either "Merge branch
        '12-jsmith' into development" or "Merge branch 'development' into 12-jsmith"
        (the second form appears when a branch was fast-forwarded into development)."""
        if development_exists:
            try:
                self.git("merge-base", "--is-ancestor", commit.sha, INTEGRATION_BRANCH)
                commit.in_development = True
            except RuntimeError:
                commit.in_development = False
        if commit.in_development:
            subjects = self.git("log", "--merges", "--reverse", "--topo-order", "--format=%s",
                                *["--author=" + author for author in authors], "--ancestry-path", commit.sha + ".." + INTEGRATION_BRANCH).splitlines()
            for subject in subjects:
                branch = working_branch_named_in(subject)
                if branch:
                    commit.branches = [branch]
                    break
            commit.on_github = True
            return
        branch_output = self.git("branch", "-r", "--contains", commit.sha, "--format=%(refname:short)")
        commit.branches = sorted(name.replace("origin/", "", 1) for name in branch_output.split()
                                 if name.startswith("origin/") and not name.endswith("/HEAD"))
        commit.on_github = bool(commit.branches)


class GitHub:
    """Read-only access to the repository's issues through GitHub's public API."""

    def __init__(self, repository_name):
        self.repository_name = repository_name
        self.token = os.environ.get("GITHUB_TOKEN", "")

    def get(self, path, parameters=None):
        url = "https://api.github.com" + path
        if parameters:
            url += "?" + urllib.parse.urlencode(parameters)
        request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                       "User-Agent": "check-my-progress"})
        if self.token:
            request.add_header("Authorization", "Bearer " + self.token)
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)

    def search_issues(self, query):
        results = []
        page = 1
        while True:
            reply = self.get("/search/issues", {"q": "repo:" + self.repository_name + " " + query,
                                                "per_page": 100, "page": page})
            results.extend(reply.get("items", []))
            if len(results) >= reply.get("total_count", 0) or not reply.get("items"):
                return results
            page += 1

    def commit_emails(self, login):
        """The author emails of this GitHub user's commits on development and main."""
        emails = set()
        for branch in ("development", "main"):
            try:
                commits = self.get("/repos/" + self.repository_name + "/commits",
                                   {"author": login, "sha": branch, "per_page": 100})
            except urllib.error.HTTPError as problem:
                if problem.code in (404, 409, 422):
                    continue
                raise
            for commit in commits:
                email = commit["commit"]["author"].get("email", "")
                if email and email != "noreply@github.com":
                    emails.add(email)
        return sorted(emails)

    def closed_by(self, number):
        issue = self.get("/repos/" + self.repository_name + "/issues/" + str(number))
        closer = issue.get("closed_by") or {}
        return closer.get("login", "")

    def comments_by(self, login, since, until):
        comments = []
        page = 1
        while True:
            batch = self.get("/repos/" + self.repository_name + "/issues/comments",
                             {"since": since + "T00:00:00Z", "per_page": 100, "page": page})
            for comment in batch:
                created = comment["created_at"][:10]
                if comment["user"]["login"].lower() == login.lower() and since <= created <= until:
                    comments.append(comment)
            if len(batch) < 100:
                return comments
            page += 1


class ProgressReport:
    """Collects the evidence and prints it."""

    def __init__(self, options):
        self.options = options
        self.repository = Repository()
        self.commits = []
        self.notes = []

    def run(self):
        if not self.options.no_fetch:
            print("Fetching every branch from GitHub...", file=sys.stderr)
            try:
                self.repository.fetch()
            except RuntimeError as problem:
                self.notes.append("Could not fetch from GitHub, so this shows your clone as it was: " + str(problem))
        elif not self.repository.tracks_every_branch():
            self.notes.append("This clone does not fetch every branch, and --no-fetch was given, so work on "
                              "branches not yet merged may be missing. Run again without --no-fetch.")
        development_exists = self.repository.has_branch(INTEGRATION_BRANCH)
        if not development_exists:
            self.notes.append("There is no `development` branch on GitHub, so merged work could not be checked.")
        self.commits = self.repository.commits_by(self.options.authors, self.options.since, self.options.until)
        for commit in self.commits:
            self.repository.describe(commit, development_exists, self.options.authors)
        self.print_heading()
        self.print_commits()
        self.print_branches()
        self.print_issues()
        self.print_things_to_check()

    def print_heading(self):
        print("# Progress for " + (self.options.login or ", ".join(self.options.authors)))
        print()
        print("Repository: " + (self.repository.github_name() or self.repository.top))
        print("Dates: " + self.options.since + " to " + self.options.until + " (inclusive, by the date each commit was written)")
        print("Commits matched by author: " + ", ".join(self.options.authors) + self.options.author_source)
        print()

    def print_commits(self):
        work = [commit for commit in self.commits if not commit.is_merge()]
        merges = [commit for commit in self.commits if commit.is_merge()]
        added = sum(commit.lines_added for commit in work)
        removed = sum(commit.lines_removed for commit in work)
        reached = sum(1 for commit in work if commit.in_development)
        print("## Commits")
        print()
        print(str(len(work)) + " commits of your own work (" + str(reached) + " already in development), "
              + str(len(merges)) + " merges; " + str(added) + " lines added and " + str(removed) + " removed.")
        print()
        if not self.commits:
            print("No commits by this author in these dates. If you know there are some, check --author (guide 21).")
            print()
            return
        for commit in self.commits:
            kind = "merge" if commit.is_merge() else ("in development" if commit.in_development else "NOT YET IN development")
            print("- " + commit.author_date + "  " + commit.sha[:7] + "  " + commit.subject)
            details = "    " + kind
            if not commit.is_merge():
                details += "; " + str(commit.files_changed) + " files, +" + str(commit.lines_added) + " -" + str(commit.lines_removed)
            if commit.branches and not commit.is_merge():
                details += "; made on " + ", ".join(commit.branches)
            print(details)
        print()

    def print_branches(self):
        branch_names = sorted({name for commit in self.commits if not commit.is_merge() for name in commit.branches
                               if name not in SHARED_BRANCHES})
        print("## Branches your work can be traced to")
        print()
        if not branch_names:
            print("None in these dates (or your work is only on development or main).")
        for name in branch_names:
            rule = "" if BRANCH_NAME_RULE.match(name) else "  (not named issue_number-username in lowercase, guide 10)"
            print("- " + name + rule)
        print()

    def print_issues(self):
        print("## Issues")
        print()
        if not self.options.login:
            print("Add --login YOUR-GITHUB-USERNAME to see your issues and comments as well.")
            print()
            return
        repository_name = self.repository.github_name()
        if not repository_name:
            print("This clone's origin is not on GitHub, so issues cannot be read.")
            print()
            return
        github = GitHub(repository_name)
        login = self.options.login
        span = self.options.since + ".." + self.options.until
        try:
            opened = github.search_issues("is:issue author:" + login + " created:" + span)
            closed_in_span = github.search_issues("is:issue is:closed closed:" + span + " involves:" + login)
            closed = [issue for issue in closed_in_span if github.closed_by(issue["number"]).lower() == login.lower()]
            assigned = github.search_issues("is:issue assignee:" + login)
            pull_requests = github.search_issues("is:pr author:" + login + " created:" + span)
            comments = github.comments_by(login, self.options.since, self.options.until)
        except urllib.error.HTTPError as problem:
            if problem.code in (403, 429):
                print("GitHub limits how often it answers without a sign-in. Wait a few minutes and try again, "
                      "or see guide 21 for using a token.")
            else:
                print("GitHub could not be read (" + str(problem) + ").")
            print()
            return
        except urllib.error.URLError as problem:
            print("GitHub could not be reached (" + str(problem.reason) + ").")
            print()
            return
        self.print_issue_list("Opened in these dates", opened)
        self.print_issue_list("Closed by you in these dates", closed)
        self.print_issue_list("Assigned to you (any date)", assigned, show_state=True)
        print("Comments on issues in these dates: " + str(len(comments)))
        for comment in comments:
            number = comment["issue_url"].rsplit("/", 1)[-1]
            first_line = comment["body"].strip().split("\n")[0][:80]
            print("- " + comment["created_at"][:10] + "  #" + number + "  " + first_line)
        print()
        if pull_requests:
            self.notes.append("You opened " + str(len(pull_requests)) + " pull request(s); the team merges its own "
                              "branches instead (guide 16).")
        unassigned_open = [issue for issue in opened if not issue.get("assignees")]
        if unassigned_open:
            self.notes.append(str(len(unassigned_open)) + " issue(s) you opened have nobody assigned; assign an issue "
                              "before starting work on it.")

    def print_issue_list(self, title, issues, show_state=False):
        print(title + ": " + str(len(issues)))
        for issue in sorted(issues, key=lambda each: each["number"]):
            state = "  [" + issue["state"] + "]" if show_state else ""
            print("- #" + str(issue["number"]) + "  " + issue["title"] + state)
        print()

    def thin_weeks(self, work):
        """The complete weeks in the dates asked for that have fewer than two pushed commits.

        Weeks are counted in sevens from the first date, so the usual two-week
        iteration gives two of them. A week that has not finished is left out."""
        thin = []
        final_day = min(datetime.date.fromisoformat(self.options.until), datetime.date.today())
        week_start = datetime.date.fromisoformat(self.options.since)
        while week_start + datetime.timedelta(days=6) <= final_day:
            week_end = week_start + datetime.timedelta(days=6)
            pushed_count = sum(1 for commit in work if commit.on_github
                               and week_start.isoformat() <= commit.author_date <= week_end.isoformat())
            if pushed_count < EXPECTED_COMMITS_EACH_WEEK:
                thin.append((week_start.isoformat(), week_end.isoformat(), pushed_count))
            week_start = week_start + datetime.timedelta(days=7)
        return thin

    def print_things_to_check(self):
        work = [commit for commit in self.commits if not commit.is_merge()]
        unlinked = [commit for commit in work if not commit.names_an_issue()]
        waiting = [commit for commit in work if not commit.in_development]
        if unlinked:
            self.notes.append(str(len(unlinked)) + " commit message(s) do not start with an issue number such as #45 "
                              "(guide 13).")
        if waiting:
            self.notes.append(str(len(waiting)) + " commit(s) have not reached development yet; merge your branch when "
                              "the work is ready (guide 16).")
        unpushed = [commit for commit in work if not commit.on_github]
        if unpushed:
            self.notes.append(str(len(unpushed)) + " commit(s) are not on GitHub yet, so nobody else (including Simon) "
                              "can see them. Do a git push (guide 13).")
        for week_start, week_end, pushed_count in self.thin_weeks(work):
            self.notes.append("Only " + str(pushed_count) + " commit(s) pushed in the week " + week_start + " to "
                              + week_end + ". The team expects at least two commits pushed every week, even if one "
                              "only records what you found out in Documentation/faq.md (guide 17).")
        print("## Things to check")
        print()
        if not self.notes:
            print("Nothing to flag.")
        for note in self.notes:
            print("- " + note)
        print()
        print("This shows the evidence, not a grade: your instructor reads what the work is, not just how much of it there is.")


def valid_date(text):
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError("dates are written YYYY-MM-DD, for example 2027-02-15")
    return text


def main():
    today = datetime.date.today()
    parser = argparse.ArgumentParser(description="Show your own contribution to this team repository over a range of dates.")
    parser.add_argument("--login", default="", help="your GitHub username, to include your issues and comments")
    parser.add_argument("--author", default="", help="the email (or name) your commits are made under; by default, "
                                                     "the emails GitHub links to --login, or else git's user.email")
    parser.add_argument("--since", type=valid_date, default=(today - datetime.timedelta(days=13)).isoformat(),
                        help="first date, YYYY-MM-DD (default: 13 days ago, so 14 days in all)")
    parser.add_argument("--until", type=valid_date, default=today.isoformat(),
                        help="last date, YYYY-MM-DD (default: today)")
    parser.add_argument("--no-fetch", action="store_true", help="use the clone as it is, without fetching from GitHub")
    options = parser.parse_args()
    if options.since > options.until:
        parser.error("--since must not be after --until")
    try:
        report = ProgressReport(options)
        options.authors = [options.author] if options.author else []
        options.author_source = ""
        if not options.authors and options.login and report.repository.github_name():
            try:
                options.authors = GitHub(report.repository.github_name()).commit_emails(options.login)
                options.author_source = " (the emails of " + options.login + "'s commits on GitHub)"
            except (urllib.error.URLError, OSError):
                options.authors = []
        if not options.authors:
            default = report.repository.default_author()
            if not default:
                parser.error("git does not know your email; give --author, or set it as in guide 08")
            options.authors = [default]
            options.author_source = " (git's user.email on this machine)"
        report.run()
    except RuntimeError as problem:
        print(str(problem), file=sys.stderr)
        print("Run this from inside your clone of the team repository.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
