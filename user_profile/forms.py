from django import forms
from .models import UserProfile


class UserProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile

        fields = [
            'first_name',
            'last_name',
            'phone_number',
            'job_title',
            'bio',
            'profile_picture',
        ]