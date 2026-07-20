from django.urls import path
from .views import complete_profile
from . import views

urlpatterns = [
    path('complete/', complete_profile, name='complete-profile'),
    path('profile/', views.profile_view, name='profile'),

    path('profiles/', views.all_profiles, name='all-profiles'),

    path('profiles/<int:user_id>/', views.staff_profile, name='staff-profile'),
]