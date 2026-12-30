"""Keep the site's own session notes in step with Django's signed-in user.

Django decides who is signed in (request.user), as it does in CDSpecCollab.
Much of this site's older code asks a different question: it reads three notes
from the session ("user", the member's number; "rank"; and "name"). Until that
code is changed to ask request.user, this middleware writes those notes afresh
on every request, from the member who belongs to the signed-in user. A change
of rank, a ban or a new name therefore takes effect on the member's next click.
"""
from django.contrib.auth import logout

from .models import Member


class MemberSessionMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            member = Member.objects.filter(user_id=request.user.pk).first()
            if member is None:
                # a signed-in user with no member: a staff user of the admin site, who is not a
                # contributor, or a user whose member has been deleted, who is signed out
                if request.session.get("user") is not None and not request.user.is_staff:
                    logout(request)
                else:
                    for note in ("user", "rank", "name"):
                        request.session.pop(note, None)
            else:
                notes = {"user": member.pk, "rank": member.ranking, "name": member.name}
                for note, value in notes.items():
                    if request.session.get(note) != value:
                        request.session[note] = value
        return self.get_response(request)
