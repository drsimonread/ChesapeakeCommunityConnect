from django.apps import AppConfig


class AccountConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'account'

    def ready(self):
        # connect what happens when django-allauth confirms an email address
        from . import signals  # noqa: F401
