from django.urls import path
from . import views

app_name = 'account'

urlpatterns = [
    # Other URLs...
    path('report/<int:user_id>/', views.report_user, name='report_user'),
]