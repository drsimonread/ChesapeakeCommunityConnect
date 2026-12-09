from django.urls import path
from . import views
#from mapViewer.views import viewMap

app_name = "boiler"
urlpatterns = [
   # path("", viewMap, name="viewMap"),
    path("about/", views.about, name="about"),
    path('help/', views.help, name='help'),
    path("privacy/", views.privacy_notice, name="privacy_notice"),
    path("cookies/", views.cookie_notice, name="cookie_notice"),
    path('accessibility/', views.accessibility_statement, name='accessibility_statement')
]