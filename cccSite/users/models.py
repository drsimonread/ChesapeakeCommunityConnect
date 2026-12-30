from django import forms
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.forms import ModelForm
from django.urls import reverse
from .storage import OverwriteStorage


#function used for saving images
def user_directory_profile(instance, filename): 
    # file will be uploaded to MEDIA_ROOT / users / <pk> / profile.<ext>
    ext = filename.split('.')[-1]
    filename="profile."+ext
    return 'users/{0}/{1}'.format(instance.pk, filename) 

# user model. self explanitory
class User(AbstractUser):
    """The site's user: Django's own user, with a single name added.

    This is the same model, field for field, as CDSpecCollab's users.User, so
    that the two sites keep their accounts in tables of the same shape. The
    user holds the username, the email address and the password; what this
    site adds for a contributor (rank, photo, "about" text) is on Member.
    """

    # first and last name do not cover name patterns around the globe
    name = models.CharField("Name of User", blank=True, max_length=255)


class Member(models.Model):
    name = models.CharField(max_length=75)
    ranking_options = (
        (2, "trusted member"),
        (98, "moderator"),
        (1, "member"),
        (99, "admin"),
        (-1, "banned"),
    )
    ranking = models.SmallIntegerField(default=1, choices=ranking_options)
    created = models.DateTimeField(auto_now=False, auto_now_add=True)
    email = models.EmailField(unique=True)
    pic = models.ImageField(upload_to=user_directory_profile, storage = OverwriteStorage(), default='default/blankprof.png')
    about = models.TextField(blank=True, default="")
    # the Django user this member signs in as. Django's users hold the password and the signed-in
    # session, as they do in CDSpecCollab; the member holds what this site adds (rank, photo, about).
    # It is empty only for a member made before sign-in moved to Django's users, or made directly in a test
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="member",
        null=True,
        blank=True,
    )
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def save(self, *args, **kwargs):
        self.email = (self.email or "").strip().lower()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None:
            kwargs["update_fields"] = set(update_fields) | {"email"}
        super().save(*args, **kwargs)

   #location
    def __str__(self):
        return self.name
    @property
    def get_absolute_url(self):
        return reverse("users:account_view", args=[str(self.pk)])
    @property
    def get_admin_url(self):
        return reverse("Janitor:manage_user", args=[str(self.pk)])
    #https://stackoverflow.com/questions/3715103/password-field-in-django-model/3715382#3715382 for making own password


# when user logs in with google, check the given google ID against this and then authenticate as user that is pointed to
# same pattern can be used to implement other log in methods
GOOGLE = "google"


def google_identity_of(member):
    """The Google account linked to this member, or None.

    The link is a django-allauth SocialAccount on the member's Django user,
    the same record CDSpecCollab keeps."""
    from allauth.socialaccount.models import SocialAccount

    if member is None or member.user_id is None:
        return None
    return SocialAccount.objects.filter(user_id=member.user_id, provider=GOOGLE).first()


def member_for_google_id(google_id):
    """The member a Google account (Google's "sub" number) is linked to, or None."""
    from allauth.socialaccount.models import SocialAccount

    link = SocialAccount.objects.filter(provider=GOOGLE, uid=google_id).select_related("user").first()
    if link is None:
        return None
    return Member.objects.filter(user_id=link.user_id).first()


def link_google(member, google_id):
    """Link a Google account to this member. Raises IntegrityError if that
    Google account is already linked to somebody."""
    from allauth.socialaccount.models import SocialAccount

    from .services import user_for

    return SocialAccount.objects.create(user=user_for(member), provider=GOOGLE, uid=google_id)


class ManageForm(ModelForm):
    class Meta:
        model = Member
        fields = ["pic", "name", "email", "about"]

        widgets = {
            
            'name': forms.TextInput(attrs={'class':'nameField'}),
            'email':forms.EmailInput(attrs={'class':'emailField'}),
            'about': forms.TextInput(attrs={'class':'aboutField'})
        }
        
class AccountCreation(models.Model):    
    MAX_PASSWORD_LENGTH = 50

    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE,
        related_name="password_accounts",
        null=True,
        blank=True,
    )
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=75, unique=True)
    displayname = models.CharField(max_length=75)
    # the Django user that holds this account's password. It is made the first time a password is set
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="signup_request",
        null=True,
        blank=True,
    )
    created = models.DateTimeField(auto_now_add=True)
    email_verified = models.BooleanField(default=False)
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.email + " | " + self.username + " | " + self.displayname

    def save(self, *args, **kwargs):
        self.email = (self.email or "").strip().lower()
        self.username = (self.username or "").strip().lower()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None:
            kwargs["update_fields"] = set(update_fields) | {"email", "username"}
        super().save(*args, **kwargs)

    def ensure_user(self):
        """Give this account its Django user, making one if it has none yet."""
        if self.user_id is None:
            username = (self.username or "").strip().lower()
            email = (self.email or "").strip().lower()
            self.user = get_user_model().objects.create_user(username=username, email=email)
            if self.pk is not None:
                self.save(update_fields=["user"])
        return self.user

    # the password's hash, which lives on the Django user. Reading it here, or giving one when the
    # account is made, is a convenience for the administration site and the tests
    @property
    def password(self):
        return self.user.password if self.user_id is not None else ""

    @password.setter
    def password(self, hashed_password):
        user = self.ensure_user()
        user.password = hashed_password
        user.save(update_fields=["password"])

    # passwords are kept by Django's user, hashed the way Django hashes them, not in this table
    def set_password(self, raw_password):
        user = self.ensure_user()
        user.set_password(raw_password)
        user.save(update_fields=["password"])

    def check_password(self, raw_password):
        return self.user_id is not None and self.user.check_password(raw_password)
