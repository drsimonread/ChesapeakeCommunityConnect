# Software Requirements Specification: Member Accounts and Authentication

[This is a worked example, not the specification of either of our projects. It describes an invented system, to show what a finished specification looks like; the [SRS guide](srs-guide.md) takes every one of its examples from it.]

## 1. Introduction

### 1.1 Purpose

The system is a web application in which visitors can read what members publish, and members, once they have logged in, can contribute content of their own. This document records how people create accounts, prove who they are and keep their accounts safe, for the client, the development team and whoever maintains the system next.

### 1.2 Scope

The system will:

- let visitors create accounts and confirm their email addresses;
- let members log in with a password, or with an account they already have elsewhere (through OAuth);
- let members recover and change their passwords;
- restrict contributions to members who have logged in.

The system will not:

- process payments;
- share members' details with other services, beyond what logging in through OAuth requires.

### 1.3 Definitions

| Term | Meaning |
|---|---|
| Visitor | Anyone using the system without logging in |
| Member | Someone with an account who has logged in |
| Moderator | A member who can hide content and suspend members |
| Session | The period during which the system remembers that a member is logged in |
| Identity provider | An outside service that vouches for who someone is, such as Google or Microsoft |
| OAuth | The standard (OAuth 2.0, with OpenID Connect) by which a member lets an identity provider confirm their identity to the system, without giving the system their password for that provider |

### 1.4 References

- The course's software development flow.
- [Using the Django authentication system (Django documentation)](https://docs.djangoproject.com/en/stable/topics/auth/default/)
- [OpenID Connect Core 1.0 (OpenID Foundation)](https://openid.net/specs/openid-connect-core-1_0.html)

## 2. Overall Description

### 2.1 Product perspective

A Django web application. Authentication extends Django's built-in user model and views.

### 2.2 Users

| User class | Who they are | What they need from the system |
|---|---|---|
| Visitor | Members of the public | To read published content without an account |
| Member | Visitors who have registered | To contribute under a name others recognise, and to keep their account safe |
| Moderator | Members trusted by the client | To remove harmful content and suspend members who break the rules |
| Administrator | The client and the instructor | To manage accounts and roles |

### 2.3 Operating environment

The system runs on a Google Cloud VM under Ubuntu, with Python 3 and Django. Users need a current web browser on a computer, tablet or phone.

### 2.4 Constraints

- Authentication uses Django's built-in authentication system, extended where needed, and an established OAuth library, rather than code written from scratch.
- Every page meets WCAG 2.1 AA.
- Secrets (the Django `SECRET_KEY`, the email account's password, the OAuth client secrets) are kept out of git.

### 2.5 Assumptions and dependencies

- An email account is available for sending confirmation and password-reset messages.
- The system is registered as an OAuth client with each identity provider it offers.
- The system is served over HTTPS once it is public.

## 3. Requirements Index

Where each requirement stands is shown on the team's board in GitHub Projects, not in this document.

| ID | Title |
| --- | --- |
| REQ-001 | Create an account |
| REQ-002 | Confirm the email address |
| REQ-003 | Log in with username and password |
| REQ-004 | Log out |
| REQ-005 | Recover an account with security questions |
| REQ-006 | Reset a forgotten password by email |
| REQ-007 | Change the password |
| REQ-008 | Only members can contribute |
| REQ-009 | Moderator and administrator roles |
| REQ-010 | Log in with an outside account (OAuth) |
| REQ-011 | Link and unlink outside accounts |
| REQ-012 | Log in with email address or username |
| REQ-013 | Password rules |
| REQ-014 | Limit repeated failed logins |
| REQ-015 | Passwords are never stored or sent readably |
| REQ-016 | OAuth credentials and data |
| REQ-017 | Sessions end |
| REQ-018 | Accessible account forms |

## 4. Functional Requirements

### 4.1 Accounts and passwords

#### REQ-001: Create an account

**Statement:** A visitor can create a member account by giving a username, an email address and a password.

**Reason:** Contributions need to be tied to a person, so that members recognise each other and moderators can act on misuse.

**Acceptance criteria:**

1. The "Sign up" page asks for a username, an email address and a password (entered twice).
2. A username already in use, an email address already in use, or two passwords that differ are refused, with a message saying which field is wrong.
3. A password that breaks the password rules (REQ-013) is refused, with a message saying which rule.
4. When everything is valid, the account is created, not yet active, and the visitor is told to check their email (REQ-002).

**Source:** Existing feature, captured in Iteration 1.

**Issues:** #120

**Tests:** `Tests/Accounts/test_req_001_create_an_account.py`.

#### REQ-002: Confirm the email address

**Statement:** A new account becomes active only when its owner follows a link sent to the email address they gave.

**Reason:** It stops people creating accounts with someone else's email address, and gives the system a working address for password resets.

**Acceptance criteria:**

1. Creating an account sends an email containing a single-use confirmation link.
2. Following the link activates the account and logs the member in.
3. A link that has already been used, or is more than 3 days old, shows a message offering to send a new one.
4. An account that has not been confirmed cannot log in, and the login page says why.

**Source:** Client meeting, Week 3.

**Issues:** #121, #122

**Tests:** `Tests/Accounts/test_req_002_confirm_the_email_address.py`.

#### REQ-006: Reset a forgotten password by email

**Statement:** A member who has forgotten their password can set a new one through a link sent to their confirmed email address.

**Reason:** Without it, a member who forgets their password loses their account and everything they have contributed. This replaces REQ-005.

**Acceptance criteria:**

1. The "Log in" page has a "Forgotten your password?" link to a page that asks for an email address.
2. Whether or not the address belongs to an account, the page says the same thing ("If that address has an account, we have sent it a link"), so that it does not reveal which addresses are registered.
3. If the address belongs to a confirmed account, the system sends it an email containing a single-use link that expires after 1 hour.
4. The link leads to a page for setting a new password, entered twice, which must meet the password rules (REQ-013).
5. A link that has been used or has expired shows a message offering to send a new one.
6. Setting a new password ends every existing session for that account, and the system sends a second email telling the member that their password was changed.
7. No more than 3 reset emails are sent to one address in an hour.

**Source:** Client meeting, Week 5.

**Issues:** #131, #132

**Tests:** `Tests/Accounts/test_req_006_reset_a_forgotten_password_by_email.py`.

#### REQ-007: Change the password

**Statement:** A logged-in member can change their password.

**Reason:** Members who suspect someone else knows their password need to change it without going through a reset.

**Acceptance criteria:**

1. The member's account page has a "Change password" link.
2. The change requires the current password as well as the new one, entered twice.
3. The new password must meet the password rules (REQ-013).
4. After the change, the member stays logged in on this browser, and every other session for the account ends.

**Source:** Client meeting, Week 5.

**Issues:** To be raised when Ready.

**Tests:** To be written.

### 4.2 Logging in and out

#### REQ-003: Log in with username and password

**Statement:** A member can log in with their username and password.

**Reason:** Members need to be recognised to contribute.

**Acceptance criteria:**

1. The "Log in" page asks for a username and a password.
2. A correct username and password log the member in and return them to the page they were on.
3. A wrong username or a wrong password gives the same message ("That username and password do not match an account"), so that the page does not reveal which usernames exist.

**Source:** Existing feature, captured in Iteration 1.

**Issues:** #123

**Tests:** `Tests/Accounts/test_req_003_log_in_with_username_and_password.py`.

**Replaced by:** REQ-012, once REQ-012 is Accepted. This requirement was built, so it is not edited.

#### REQ-004: Log out

**Statement:** A member can log out from any page.

**Reason:** Members using shared computers, such as those in a library, need to end their session.

**Acceptance criteria:**

1. Every page shown to a logged-in member has a "Log out" link in the same place.
2. Logging out ends the session and returns the member to the home page, with a message saying they have logged out.
3. After logging out, pressing the browser's Back button does not show pages that need a member to be logged in.

**Source:** Existing feature, captured in Iteration 1.

**Issues:** #124

**Tests:** `Tests/Accounts/test_req_004_log_out.py`.

#### REQ-010: Log in with an outside account (OAuth)

**Statement:** A visitor can create an account, and a member can log in, using an account they already have with an identity provider, through OAuth 2.0 and OpenID Connect.

**Reason:** Many users would rather not remember another password, and an identity provider's own security (such as two-factor authentication) then protects their account here too.

**Acceptance criteria:**

1. The "Log in" and "Sign up" pages offer "Continue with Google" and "Continue with Microsoft" buttons.
2. Choosing one sends the visitor to that provider's own sign-in page, which asks them to approve sharing their name and email address with the system, and nothing more.
3. If the visitor approves, and no account has that provider identity or that email address, the system creates an account (choosing a username from the name, which the member can change later), with the email address already confirmed, and logs them in.
4. If the provider identity is already linked to an account, the system logs that account in.
5. If the email address belongs to an existing account that is not yet linked to this provider, the system does not log in or link automatically: it asks for that account's password first, then links the two (REQ-011).
6. If the visitor cancels or refuses at the provider, they return to the "Log in" page with a message saying that they were not logged in.
7. An account created this way has no password until the member sets one (REQ-007 does not apply until then; REQ-006 lets them set one).

**Source:** Client meeting, Week 5.

**Issues:** #135, #136

**Tests:** `Tests/Accounts/test_req_010_log_in_with_an_outside_account.py`.

#### REQ-011: Link and unlink outside accounts

**Statement:** A member can see which outside accounts are linked to their account, link another, and unlink one.

**Reason:** Members change providers, and need a way to stop one being able to log them in.

**Acceptance criteria:**

1. The member's account page lists each linked identity provider and the email address it gave.
2. "Link" next to an unlinked provider goes through that provider's sign-in, then links it.
3. An outside account already linked to a different member cannot be linked, and the page says so.
4. "Unlink" removes the link after the member confirms.
5. The last way of logging in cannot be removed: a member with no password and one linked provider is asked to set a password before unlinking it.

**Source:** Client meeting, Week 5.

**Issues:** To be raised when Ready.

**Tests:** To be written.

#### REQ-012: Log in with email address or username

**Statement:** A member can log in with either their username or their email address, together with their password.

**Reason:** Members often forget their username but remember their email address. This replaces REQ-003.

**Acceptance criteria:**

1. The "Log in" page asks for "Username or email address" and a password.
2. Either a correct username or a correct confirmed email address, with the right password, logs the member in and returns them to the page they were on.
3. Any wrong combination gives the same message as REQ-003, criterion 3.
4. Every test written for REQ-003 still passes.

**Source:** Client feedback at the Iteration 3 review.

**Issues:** To be raised when Ready.

**Tests:** To be written.

### 4.3 Access and roles

#### REQ-008: Only members can contribute

**Statement:** Only a logged-in member can add content; visitors can read everything that has been published.

**Reason:** The client wants the content open to read, but every contribution tied to an account.

**Acceptance criteria:**

1. A visitor sees published content, but no controls for adding to it; in their place is a "Log in to contribute" link.
2. A visitor who goes straight to a contribution page (for example by typing its address) is sent to the "Log in" page, and back to the contribution page after logging in.
3. A logged-in member sees and can use every contribution control.

**Source:** Client meeting, Week 3.

**Issues:** #126, #127

**Tests:** `Tests/Access/test_req_008_only_members_can_contribute.py`.

#### REQ-009: Moderator and administrator roles

**Statement:** An administrator can make a member a moderator, and a moderator can hide content and suspend members.

**Reason:** The client needs trusted volunteers to deal with spam and abuse without giving them full control of the system.

**Acceptance criteria:**

1. [To be agreed with the client: can moderators see hidden content, and can a suspension be temporary?]

**Source:** Client meeting, Week 7.

**Issues:** None yet.

**Tests:** None yet.

## 5. Non-Functional Requirements

### 5.1 Security

#### REQ-013: Password rules

**Statement:** The system refuses passwords that are easy to guess.

**Reason:** Weak passwords are the commonest way accounts are taken over.

**Acceptance criteria:**

1. A password must be at least 10 characters long.
2. A password made only of digits is refused.
3. A password on Django's list of common passwords is refused.
4. A password too similar to the member's username or email address is refused.
5. Each refusal says which rule the password broke.

**Source:** Instructor, Iteration 1.

**Issues:** #125

**Tests:** `Tests/NonFunctional/test_req_013_password_rules.py`.

#### REQ-014: Limit repeated failed logins

**Statement:** After repeated failed attempts to log in to one account, the system stops accepting attempts for that account for a while.

**Reason:** It stops someone guessing a member's password by trying thousands of possibilities.

**Acceptance criteria:**

1. After 5 failed attempts for the same account within 15 minutes, further attempts for that account are refused for 15 minutes, even with the right password.
2. The message shown during that time says that too many attempts have been made and when to try again, without saying whether the account exists.
3. A successful login resets the count.
4. Other accounts are not affected, and logging in through OAuth (REQ-010) is not affected.

**Source:** Client meeting, Week 5.

**Issues:** #133

**Tests:** `Tests/NonFunctional/test_req_014_limit_repeated_failed_logins.py`.

#### REQ-015: Passwords are never stored or sent readably

**Statement:** The system never stores, displays, logs or emails a password in a form that can be read.

**Reason:** If the database or a log file were ever exposed, members' passwords (which many reuse on other sites) must not be.

**Acceptance criteria:**

1. Passwords are stored only as salted hashes, using Django's password hashers.
2. No page, email or log file contains a password, including on failed logins and in error messages.
3. On the public site, every page that takes a password, and every OAuth sign-in and return address, is served only over HTTPS.

**Source:** Instructor, Iteration 1.

**Issues:** #128

**Tests:** `Tests/NonFunctional/test_req_015_passwords_are_never_stored_or_sent_readably.py`.

#### REQ-016: OAuth credentials and data

**Statement:** The system keeps its OAuth credentials secret, asks identity providers for as little as possible, and keeps nothing from them that it does not need.

**Reason:** A leaked client secret would let someone impersonate the system to the identity provider, and members expect a login button not to hand over their contacts or files.

**Acceptance criteria:**

1. Each provider's client ID and client secret are read from environment variables, never from a file in git.
2. The system asks each provider only for the `openid`, `email` and `profile` scopes.
3. The system stores only the provider's identifier for the member, the email address and the name; it does not keep the provider's access or refresh tokens after login.
4. Every sign-in uses the OAuth `state` parameter and PKCE, and a return to the system without a matching `state` is refused.
5. Each provider is registered with only the system's own HTTPS return addresses.

**Source:** Instructor, Iteration 3.

**Issues:** #137

**Tests:** `Tests/NonFunctional/test_req_016_oauth_credentials_and_data.py`.

#### REQ-017: Sessions end

**Statement:** A member's session ends after a period without activity, unless they asked to be remembered.

**Reason:** Members on shared computers may forget to log out (REQ-004).

**Acceptance criteria:**

1. [To be agreed with the client: how long should a session last, and should the "Log in" page offer "Remember me"?]

**Source:** Client meeting, Week 7.

**Issues:** None yet.

**Tests:** None yet.

### 5.2 Performance

None yet.

### 5.3 Accessibility

#### REQ-018: Accessible account forms

**Statement:** The sign-up, log-in, password-reset, change-password and linked-accounts pages can be used with a keyboard alone and with a screen reader.

**Reason:** Every page must meet WCAG 2.1 AA (section 2.4), and forms are where accessibility most often fails.

**Acceptance criteria:**

1. Every field has a visible label tied to it, so that a screen reader reads the label with the field.
2. Every form, and every "Continue with" button, can be reached and used with the keyboard alone, in a sensible order.
3. An error message appears next to the field it concerns, is tied to that field, and is announced by a screen reader when the form is submitted.
4. No form uses a CAPTCHA that has no accessible alternative.

**Source:** Instructor, Iteration 2.

**Issues:** #134

**Tests:** `Tests/NonFunctional/test_req_018_accessible_account_forms.py`, and manual check M-018-1 (with VoiceOver or NVDA) in `Tests/manual-checks.md`.

### 5.4 Reliability and availability

None yet.

## 6. External Interfaces

- **Email service:** the system sends confirmation (REQ-002), password-reset and password-changed (REQ-006) messages through an SMTP email account, whose address and password are kept in environment variables.
- **Identity providers:** the system signs members in through Google and Microsoft using OAuth 2.0 with OpenID Connect (REQ-010, REQ-011). It sends each provider its client ID and the requested scopes, and receives an ID token giving the member's provider identifier, email address and name (REQ-016).

## 7. Withdrawn Requirements

#### REQ-005: Recover an account with security questions

**Statement:** A member who has forgotten their password can set a new one by answering security questions chosen when they signed up.

**Reason it was wanted:** A way back into an account for members who cannot reach their email.

**Reason it was withdrawn:** At the Week 5 client meeting, the team showed that answers to security questions (a pet's name, a first school) can often be found or guessed, and the client agreed to rely on email instead. Replaced by REQ-006.

**Source:** Client meeting, Week 3; withdrawn at the client meeting, Week 5.

---

*Prepared by Simon Read with help from Claude Opus 5.5, an AI model made by Anthropic.*
