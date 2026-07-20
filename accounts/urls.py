from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import LoginForm

urlpatterns = [
    # SIGNUP
    path('signup/', views.signup_view, name='signup'),

    # LOGIN
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html', authentication_form=LoginForm), name='login'),

    # LOGOUT
    path('logout/', views.logout_view, name='logout'),

    # DASHBOARD
    path('dashboard/', views.dashboard, name='dashboard'),

    path('departments/', views.department_list, name='department-list'),

    path('departments/create/', views.create_department, name='create-department'),

    
]