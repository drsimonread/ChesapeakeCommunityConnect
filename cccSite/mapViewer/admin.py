from django.contrib import admin
from django.utils import timezone
from Janitor.models import CommentReport
from .models import *
# Register your models here.
admin.site.register(MapTag)

@admin.register(MapPost)
class MapPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'guest_email', 'visibility', 'get_created_date', 'get_tags')
    list_filter = ('visibility', 'tags', 'created')
    search_fields = ('title', 'content', 'description', 'guest_email', 'author__name', 'author__email')
    ordering = ('created',)  # Oldest to newest
    readonly_fields = ('created',)
    
    fieldsets = (
        ('Post Information', {
            'fields': ('title', 'content', 'description', 'author', 'guest_email')
        }),
        ('Location', {
            'fields': ('geoCode',)
        }),
        ('Post Settings', {
            'fields': ('tags', 'visibility', 'created')
        }),
    )
    
    def get_created_date(self, obj):
        """Format the created date in a human-readable format"""
        if obj.created:
            # Convert to local time and format in 12-hour format with AM/PM
            local_time = timezone.localtime(obj.created)
            return local_time.strftime('%Y-%m-%d %I:%M %p')
        return 'Not set'
    get_created_date.short_description = 'Created'
    get_created_date.admin_order_field = 'created'
    
    def get_tags(self, obj):
        return ", ".join([tag.name for tag in obj.tags.all()])
    get_tags.short_description = 'Tags'


class CommentReportInline(admin.TabularInline):
    model = CommentReport
    extra = 0


@admin.register(PostComment)
class PostCommentAdmin(admin.ModelAdmin):
    list_display = ("id", "comment_preview", "author_label", "post", "parent", "created")
    list_filter = ("created", "post")
    search_fields = ("content", "author__name", "author__email", "post__title")
    list_select_related = ("author", "post", "parent")
    readonly_fields = ("created",)
    inlines = (CommentReportInline,)
    ordering = ("-created",)

    @admin.display(description="Comment")
    def comment_preview(self, obj):
        return obj.content[:80]