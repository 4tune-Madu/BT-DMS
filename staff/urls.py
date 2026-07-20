from django.urls import path
from . import views

urlpatterns = [
    path('', views.staff_list, name='staff-list'),
    path('update/<int:user_id>/', views.update_staff, name='update-staff'),
    path('delete/<int:user_id>/', views.delete_staff, name='delete-staff'),
]