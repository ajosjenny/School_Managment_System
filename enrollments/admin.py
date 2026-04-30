from django.contrib import admin
from .models import Enrollment

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'status', 'date_enrolled', 'grade')
    list_filter = ('status', 'subject')
