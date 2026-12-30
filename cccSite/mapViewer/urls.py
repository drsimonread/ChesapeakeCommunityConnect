from django.urls import path
from . import views

app_name = "mapViewer"

urlpatterns = [
    path("", views.viewMap, name="default"),
    path("search/", views.post_list, name="post_list"),
    path("post/<int:want>", views.post_detail, name="post_detail"),
    path("notifications/", views.notifications, name="notifications"),
    path('api/get-posts-and-tags/', views.get_posts_and_tags, name="get_posts_and_tags"),
    path("post/<int:want>/edit/", views.edit_post, name="edit_post"),
path("post/<int:want>/delete/", views.delete_post, name="delete_post"),
    # Add other URL patterns here
]
