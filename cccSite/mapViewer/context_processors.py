from .models import Notification


def unread_notification_count(request):
    member_id = request.session.get("user")
    count = (
        Notification.objects.filter(recipient_id=member_id, is_read=False).count()
        if member_id
        else 0
    )
    return {"unread_notification_count": count}
