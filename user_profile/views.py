from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import UserProfileForm


@login_required
def complete_profile(request):

    profile = request.user.userprofile

    if request.method == 'POST':

        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            profile = form.save(commit=False)
            profile.profile_completed = True
            profile.save()

            return redirect('dashboard')

    else:

        form = UserProfileForm(
            instance=profile
        )

    return render(
        request,
        'user_profile/complete_profile.html',
        {'form': form}
    )

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def profile_view(request):

    profile = request.user.userprofile

    return render(
        request,
        'user_profile/profile.html',
        {
            'profile': profile
        }
    )

from django.contrib.auth.decorators import user_passes_test
from accounts.models import User


def is_admin(user):
    return user.is_superuser


@login_required
@user_passes_test(is_admin)
def all_profiles(request):

    users = User.objects.all()

    return render(
        request,
        'user_profile/all_profiles.html',
        {
            'users': users
        }
    )

from django.shortcuts import get_object_or_404


@login_required
@user_passes_test(is_admin)
def staff_profile(request, user_id):

    user = get_object_or_404(
        User,
        id=user_id
    )

    return render(
        request,
        'user_profile/staff_profile.html',
        {
            'staff_user': user
        }
    )