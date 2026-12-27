"""What happens when django-allauth confirms an email address."""
from allauth.account.signals import email_confirmed
from django.dispatch import receiver

from .models import AccountCreation


@receiver(email_confirmed)
def mark_request_confirmed(sender, request, email_address, **kwargs):
    """Note on the account request that its address is confirmed, so that it
    can be reviewed by a moderator."""
    account = AccountCreation.objects.filter(
        user_id=email_address.user_id,
        status__in=("pending", "accepted"),
    ).first()
    if account is None or account.email_verified:
        return
    account.email_verified = True
    update_fields = ["email_verified"]
    # an account accepted before its address was confirmed goes back to waiting for review
    if account.status == "accepted" and account.member_id is None:
        account.status = "pending"
        update_fields.append("status")
    account.save(update_fields=update_fields)
