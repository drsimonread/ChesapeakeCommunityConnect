from django.contrib import admin

from .models import CommentReport


@admin.register(CommentReport)
class CommentReportAdmin(admin.ModelAdmin):
    list_display = ("id", "comment", "post_title", "comment_author", "reason")
    list_filter = ("comment__post",)
    search_fields = (
        "reason",
        "comment__content",
        "comment__author__name",
        "comment__author__email",
        "comment__post__title",
    )
    list_select_related = ("comment__author", "comment__post")

    @admin.display(description="Post", ordering="comment__post__title")
    def post_title(self, obj):
        return obj.comment.post.title

    @admin.display(description="Comment author", ordering="comment__author__name")
    def comment_author(self, obj):
        return obj.comment.author_label
from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(PostReport)
admin.site.register(CommentReport)
admin.site.register(UserReport)