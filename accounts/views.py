from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignupForm

#Helper function for amin access
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from .models import Department
from .forms import DepartmentForm


def is_admin(user):
    return user.is_superuser

# SIGNUP
def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {'form': form})


# DASHBOARD (protected page)
@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from user_profile.models import UserProfile


@login_required
def dashboard_view(request):

    # Ensure profile exists
    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    # Force profile completion
    if not profile.profile_completed:
        return redirect('complete-profile')

    # Superuser dashboard
    if request.user.is_superuser:
        return render(request, 'dashboards/admin_dashboard.html')

    # Department-based dashboard (REAL LOGIC)
    department = request.user.department

    if department is None:
        return render(request, 'dashboards/default_dashboard.html')

    # Dynamic template based on Department NAME
    template = f"dashboards/{department.name.lower().replace(' ', '_')}_dashboard.html"

    return render(request, template)


@login_required
@user_passes_test(is_admin)
def department_list(request):

    departments = Department.objects.all()

    return render(
        request,
        'accounts/department_list.html',
        {
            'departments': departments
        }
    )

@login_required
@user_passes_test(is_admin)
def create_department(request):

    if request.method == 'POST':

        form = DepartmentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('department-list')

    else:

        form = DepartmentForm()

    return render(
        request,
        'accounts/create_department.html',
        {
            'form': form
        }
    )