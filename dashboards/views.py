from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from user_profile.models import UserProfile


@login_required
def dashboard_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if not profile.profile_completed:
        return redirect('complete-profile')

    # SUPER ADMIN
    if request.user.is_superuser:
        return render(
            request,
            'dashboards/admin_dashboard.html'
        )

    # NO DEPARTMENT
    if not request.user.department:
        return render(
            request,
            'dashboards/default_dashboard.html'
        )

    dept_slug = request.user.department.slug

    template = f"dashboards/{dept_slug}_dashboard.html"

    return render(request, template)