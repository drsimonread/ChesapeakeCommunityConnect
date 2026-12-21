from django.db import models
from account.models import Member
from django.urls import reverse



class MapTag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

# this will be the ideal post model. we would serialize this to widgets using djangos JSON serialize functionality on the specific fields
class MapPost(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    # SET_NULL: when a member deletes their account their posts stay, shown as by "Former member" (issue #150)
    author = models.ForeignKey(Member, on_delete=models.SET_NULL, blank=True, null=True)
    author_deleted = models.BooleanField(default=False)  # True when the author deleted their account
    guest_email = models.EmailField(blank=True, null=True)
    description = models.TextField()
    geoCode = models.JSONField()
    tags = models.ManyToManyField(MapTag, related_name="posts", blank=True)
    created = models.DateTimeField(auto_now_add=True)
    visible_options = (
        (-1,"denied"),
        (0, "pending"),
        (1 , "visible"),
    )
    visibility = models.SmallIntegerField(default=0, choices=visible_options)
    comments_enabled = models.BooleanField(default=True)
    PROJECT_TYPES = (
        ("individual", "Individual"),
        ("organization", "Organization"),
    )

    PROJECT_STATUSES = (
        ("active", "Active"),
        ("inactive", "Inactive"),
        ("finished", "Finished"),
    )

    project_type = models.CharField(
        max_length=20,
        choices=PROJECT_TYPES,
        blank=True,
        default="",
    )

    project_status = models.CharField(
        max_length=20,
        choices=PROJECT_STATUSES,
        blank=True,
        default="",
    )
    # who to show as the author: the member, "Former member" if they deleted their account, or a guest
    @property
    def author_label(self):
        if self.author:
            return str(self.author)
        return "Former member" if self.author_deleted else "Guest contributor"

    def __str__(self):
        return f"{self.title} by {self.author_label}"
    @property
    def get_absolute_url(self):
        return reverse("mapViewer:post_detail", args=[str(self.pk)])

class Bookmark(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="bookmarks")
    post = models.ForeignKey(MapPost, on_delete=models.CASCADE, related_name="bookmarks")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created",)
        constraints = [
            models.UniqueConstraint(fields=["member", "post"], name="unique_member_post_bookmark"),
        ]

    def __str__(self):
        return f"{self.member} bookmarked {self.post}"

class PostComment(models.Model):
    post = models.ForeignKey(MapPost, on_delete=models.CASCADE, related_name="comments")
    # null once the author deletes their account; the comment stays, shown as by "Former member" (issue #150)
    author = models.ForeignKey(Member, on_delete=models.SET_NULL, null=True, blank=True, related_name="post_comments")
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, related_name="replies",
        null=True, blank=True,
    )
    content = models.TextField(max_length=10000)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created",)

    @property
    def author_label(self):
        return str(self.author) if self.author else "Former member"

    def __str__(self):
        return f"Comment by {self.author_label} on {self.post}"
    #https://forum.djangoproject.com/t/url-template-tag-get-absolute-url-and-views/21249
    #https://levelup.gitconnected.com/django-quick-tips-get-absolute-url-1c22321f806b


class Notification(models.Model):
    POST_COMMENT = "post_comment"
    COMMENT_REPLY = "comment_reply"
    TYPE_CHOICES = (
        (POST_COMMENT, "Comment on your post"),
        (COMMENT_REPLY, "Reply to your comment"),
    )

    recipient = models.ForeignKey(
        Member, on_delete=models.CASCADE, related_name="notifications"
    )
    actor = models.ForeignKey(
        Member, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="sent_notifications",
    )
    post = models.ForeignKey(MapPost, on_delete=models.CASCADE, related_name="notifications")
    comment = models.ForeignKey(
        PostComment, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="notifications",
    )
    notification_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    created = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ("-created",)

    def __str__(self):
        return f"{self.get_notification_type_display()} for {self.recipient}"
