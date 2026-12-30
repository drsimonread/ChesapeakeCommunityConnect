# Deleting an account (GDPR-08, issue #150)

Members can delete their own account. A moderator can also delete one when someone asks by email.
Both use the same code (`delete_member` in `cccSite/account/services.py`), so the result is the same.

## What deleting an account does

| Deleted | Kept |
|---|---|
| The member: name, email address, "about" text, rank | Their map posts and comments, shown as by **"Former member"** with no link back to them |
| Their profile photo file (`media/users/<id>/`) | Replies by other people to their comments |
| Their password account (`AccountCreation`) and Google link (`GLogIn`) | Reports about their posts or comments (these are about the content, not the person) |
| Their sessions, so they are signed out on every device | |
| Reports about them (`UserReport`) | |

Decision (Nov 2026): posts and comments are **kept** as "Former member" rather than deleted, so that map content
and other people's discussions survive. A member who wants their posts removed should ask a moderator to remove them
**before** deleting the account, because afterwards the posts can no longer be linked to them.

## Self-service: "Delete my account"

Signed-in members go to **Edit Account → Delete my account** (`/account/delete/`). They must:

1. Re-enter their password, or re-confirm with Google if they sign in with Google (valid for five minutes).
2. Read the warning, which says what is deleted and how many of their posts and comments will stay.
3. Tick "I understand…" and press **Delete my account**.

## When a request arrives by email

The law gives us **one month from the day the request arrives** to do it. If a request is unusually complex,
this can be extended by up to two more months, but the person must be told within the first month, with the reason.

1. **Log it the day it arrives.** Note the date received and the deadline (one month later) in the deletion
   request log. Keep only what is needed: dates, which moderator handled it, and the member number.
2. **Check it really is the account holder.** Only act on a request sent from the email address on the account
   (search for it under **Users** in `/DJadmin/`). If it came from another address, reply to the account's
   address and ask them to confirm from there. Don't ask for ID documents.
3. **Ask about their posts.** Reply asking whether they also want their posts and comments removed. If so, remove
   those first, while you can still find them.
4. **Delete the account**, in either of two ways:
   - In `/DJadmin/`: **Users** → tick the member → choose **Delete selected users** → confirm.
   - On the server: `python manage.py delete_member their@email.com`, then type `DELETE` to confirm.

   Both run the same code as "Delete my account". Don't delete them any other way (for example in the database
   directly), or their photo, sessions and sign-in records may be left behind.
5. **Check the contact messages** at `/admin/messages/` for messages from their address, and delete any that are
   no longer needed.
6. **Reply to confirm** the account has been deleted, then record the date completed in the log.

Backups may still contain the account until they are replaced; that is covered by the retention rules (GDPR-06, #148).
