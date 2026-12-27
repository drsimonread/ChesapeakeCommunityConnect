"""django-allauth's account app, under a label of its own.

allauth's account app calls itself "account", and so does this project's own
account app. Django refuses two apps with one label, so we list this
configuration in INSTALLED_APPS in place of "allauth.account". The code is
allauth's, unchanged; only the label differs.
"""
from allauth.account.apps import AccountConfig


class AllauthAccountConfig(AccountConfig):
    label = "allauth_account"
