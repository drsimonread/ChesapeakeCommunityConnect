# deletes a member and their personal data, for handling a deletion request that arrives by email (issue #150).
# usage: python manage.py delete_member someone@example.com
# see Documentation/Privacy/deleting-an-account.md for the full process
from django.core.management.base import BaseCommand, CommandError

from account.models import Member
from account.services import delete_member
from mapViewer.models import MapPost, PostComment


class Command(BaseCommand):
    help = "Delete a member and their personal data. Their posts and comments stay, shown as by \"Former member\"."

    def add_arguments(self, parser):
        parser.add_argument("email", help="the email address of the member's account")
        parser.add_argument("--yes", action="store_true", help="delete without asking for confirmation")

    def handle(self, *args, email, yes, **options):
        member = Member.objects.filter(email__iexact=email.strip()).first()
        if member is None:
            raise CommandError(f"No member uses the email address {email}.")

        posts = MapPost.objects.filter(author=member).count()
        comments = PostComment.objects.filter(author=member).count()
        self.stdout.write(
            f"Member #{member.pk}: {member.name} <{member.email}>, joined {member.created:%Y-%m-%d}\n"
            f"Their {posts} post(s) and {comments} comment(s) will stay, shown as by \"Former member\"."
        )
        if not yes and input("Type DELETE to delete this member: ").strip() != "DELETE":
            raise CommandError("Cancelled. Nothing was deleted.")

        delete_member(member)
        self.stdout.write(self.style.SUCCESS("Deleted. Record the date in the deletion request log."))
