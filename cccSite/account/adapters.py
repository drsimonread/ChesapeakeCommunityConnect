"""How django-allauth is fitted to this site.

allauth does two jobs here, the same two it does in CDSpecCollab: it keeps
each account's email address and confirms it through a link, and it keeps
the link between an account and a Google account. The pages themselves are
this site's own.
"""
from allauth.account.adapter import DefaultAccountAdapter
from django.urls import reverse


class AccountAdapter(DefaultAccountAdapter):

    def is_open_for_signup(self, request):
        # accounts are asked for on this site's own sign-up page, and wait for an administrator;
        # allauth's own sign-up page is not used
        return False

    def get_email_verification_redirect_url(self, email_address):
        return reverse("account:email_confirmed")
