from django import forms
from django.contrib import admin
from django.contrib import messages
from . import models
from .services import approve_signup, delete_member


# Register your models here.
# deleting a member here goes through delete_member, the same as "Delete my account" (issue #150):
# their posts and comments stay as "Former member", and their photo, sign-ins and sessions are removed
@admin.register(models.Member)
class MemberAdmin(admin.ModelAdmin):
    search_fields = ("name", "email")
    list_display = ("name", "email", "ranking", "created")

    def delete_model(self, request, obj):
        delete_member(obj)

    def delete_queryset(self, request, queryset):
        for member in queryset:
            delete_member(member)

    # the admin's history log normally records the deleted member's name; record only their number
    def log_deletion(self, request, obj, object_repr):  # Django before 5.1
        return super().log_deletion(request, obj, f"Member #{obj.pk}")

    def log_deletions(self, request, queryset):  # Django 5.1 and later
        from django.contrib.admin.models import DELETION, LogEntry
        from django.contrib.contenttypes.models import ContentType

        content_type = ContentType.objects.get_for_model(models.Member)
        for member in queryset:
            LogEntry.objects.create(
                user_id=request.user.pk, content_type=content_type, object_id=str(member.pk),
                object_repr=f"Member #{member.pk}", action_flag=DELETION,
            )


class AccountCreationAdminForm(forms.ModelForm):
    new_password = forms.CharField(
        max_length=models.AccountCreation.MAX_PASSWORD_LENGTH,
        required=False,
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )
    confirm_password = forms.CharField(
        max_length=models.AccountCreation.MAX_PASSWORD_LENGTH,
        required=False,
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
    )

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("new_password")
        if not password and self.instance._state.adding:
            self.add_error("new_password", "Enter a password.")
        elif password != cleaned_data.get("confirm_password"):
            self.add_error("confirm_password", "The passwords do not match.")
        if (
            "status" in self.changed_data
            and cleaned_data.get("status") == "accepted"
            and not self.instance.email_verified
        ):
            self.add_error("status", "The email address must be verified before approval.")
        return cleaned_data


@admin.register(models.AccountCreation)
class AccountCreationAdmin(admin.ModelAdmin):
    form = AccountCreationAdminForm
    list_display = ('email', 'username', 'displayname', 'email_verified', 'status', 'created')
    list_filter = ('status', 'created')
    search_fields = ('email', 'username', 'displayname')
    ordering = ('created',)  # Oldest to newest
    readonly_fields = ('created', 'email_verified', 'member')
    actions = ['accept_requests', 'reject_requests']

    fieldsets = (
        ('User Information', {
            'fields': ('email', 'username', 'displayname')
        }),
        ('Account Details', {
            'fields': ('new_password', 'confirm_password')
        }),
        ('Request Status', {
            'fields': ('email_verified', 'status', 'member')
        }),
        ('Request Information', {
            'fields': ('created',),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        password = form.cleaned_data["new_password"]
        if password:
            obj.set_password(password)
        if not change:
            super().save_model(request, obj, form, change)
            return

        update_fields = [
            field for field in form.changed_data
            if field not in ("new_password", "confirm_password")
        ]
        if password:
            update_fields.append("password")

        should_approve = obj.status == "accepted" and "status" in update_fields
        if should_approve:
            update_fields.remove("status")
        obj.save(update_fields=update_fields)

        if should_approve and not approve_signup(obj, from_status=form.initial["status"]):
            obj.refresh_from_db(fields=("status", "member"))
            self.message_user(
                request,
                "Could not approve the request. Check that its email is verified and available.",
                messages.WARNING,
            )

    def accept_requests(self, request, queryset):
        pending = list(queryset.filter(status="pending"))
        accepted = sum(approve_signup(account) for account in pending)
        skipped = len(pending) - accepted
        if accepted:
            self.message_user(request, f'{accepted} verified account request(s) were approved.', messages.SUCCESS)
        if skipped:
            self.message_user(
                request,
                f'{skipped} request(s) were not approved because the email is unverified or already belongs to a member.',
                messages.WARNING,
            )
        if not accepted and not skipped:
            self.message_user(request, 'No pending account requests were selected.', messages.WARNING)
    accept_requests.short_description = "Accept selected account requests"

    def reject_requests(self, request, queryset):
        """Reject selected account requests"""
        updated = queryset.filter(status='pending').update(status='rejected')
        if updated:
            self.message_user(request, f'{updated} account request(s) were rejected.', messages.SUCCESS)
        else:
            self.message_user(request, 'No pending requests were selected.', messages.WARNING)
    reject_requests.short_description = "Reject selected account requests"


# the site's users (users.User) in the administration site, with Django's own pages for them
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin


@admin.register(models.User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (("Name", {"fields": ("name",)}),)
    list_display = ("username", "email", "name", "is_staff", "is_active")
    search_fields = ("username", "email", "name")
