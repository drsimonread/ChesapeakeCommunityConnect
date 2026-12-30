Run the following commands to apply the database changes:

python manage.py makemigrations
python manage.py migrate


Optional: Add admin interface
from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('reported_user', 'reported_by', 'reason', 'created_at')
    search_fields = ('reported_user__username', 'reported_by__username', 'reason')