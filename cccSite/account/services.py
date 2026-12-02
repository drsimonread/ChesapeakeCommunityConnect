from django.db import IntegrityError, transaction

from .models import AccountCreation, Member


def approve_signup(account, *, from_status="pending"):
    try:
        with transaction.atomic():
            current = AccountCreation.objects.select_for_update().filter(
                pk=account.pk, status=from_status, email_verified=True,
            ).first()
            if current is None:
                return False

            if current.member_id is None:
                if Member.objects.filter(email__iexact=current.email).exists():
                    return False
                current.member = Member.objects.create(
                    name=current.displayname,
                    email=current.email,
                    ranking=1,
                )
            current.status = "accepted"
            current.save(update_fields=("member", "status"))
    except IntegrityError:
        return False

    account.member = current.member
    account.status = current.status
    return True
