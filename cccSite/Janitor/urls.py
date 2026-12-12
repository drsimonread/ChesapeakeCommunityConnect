from django.urls import path
from . import views

app_name = "Janitor"
urlpatterns = [
    path("", views.default, name="default"),
    path("messages/", views.contactList, name="messageList"),
    path("member/", views.memberList, name="memberList"),
    path("member/<int:want>", views.member_manage, name="manage_user"),
    path("posts/pending/", views.pendingPostList, name="pending_posts"),
    path("comments/", views.commentList, name="comment_list"),
    path('reports/', views.reportList, name="reportList"),
    path('tags/', views.tagList, name = "tagList"),
]