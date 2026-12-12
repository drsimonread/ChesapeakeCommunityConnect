from django.urls import path
from . import views

app_name = "account"

urlpatterns = [
    path("", views.default, name="default"),
    path("signin/", views.signin, name="signin"),
    path("signin-form/", views.signin_form, name="signin_form"),
    path("signup/", views.signup, name="signup"),
    path("verify-email/<str:token>/", views.verify_email, name="verify_email"),
    path("forgot-password/", views.forgot_password, name="forgot_password"),
    path("reset-password/<uidb64>/<token>/", views.reset_password, name="reset_password"),
    path("authG/", views.authG, name="authG"),
    path("signout/", views.signout, name="signout"),
    path("manage/", views.manage, name='manage'),
    path("download-data/", views.download_data, name="download_data"),
    path("delete/", views.delete_account, name="delete_account"),
    path("delete/google/", views.delete_account_google, name="delete_account_google"),
    path("deleted/", views.account_deleted, name="account_deleted"),
    path("my-forums/", views.my_forums, name="my_forums"),
    path("create-forum/", views.create_forum, name="create_forum"),
    path("view/", views.account_all, name="account_list"),
    path("view/<want>", views.account_view, name='account_view'),
    path("report-user/", views.report_user, name="report_user"),
    path("bookmark/<int:post_id>/", views.toggle_bookmark, name="toggle_bookmark")
]
