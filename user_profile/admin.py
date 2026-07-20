from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'user',
        'phone_number',
        'job_title',
        'profile_completed',
    )

    search_fields = (
        'first_name',
        'last_name',
        'user__email',
        'phone_number',
    )

