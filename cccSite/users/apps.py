from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'

    def ready(self):
        # connect what happens when django-allauth confirms an email address
        from . import signals  # noqa: F401
