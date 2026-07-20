from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import User, Department

def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def staff_list(request):
    staff = User.objects.all()
    departments = Department.objects.all()

    return render(request, 'staff/staff_list.html', {
        'staff': staff,
        'departments': departments
    })

@login_required
@user_passes_test(is_admin)
def update_staff(request, user_id):

    user = get_object_or_404(User, id=user_id)

    departments = Department.objects.all()

    if request.method == 'POST':

        user.is_active = request.POST.get('is_active') == 'on'

        dept_id = request.POST.get('department')

        if dept_id:
            user.department = Department.objects.get(id=dept_id)

        user.save()
        return redirect('staff-list')

    return render(request, 'staff/update_staff.html', {
        'user': user,
        'departments': departments
    })

    
@login_required
@user_passes_test(is_admin)
def delete_staff(request, user_id):

    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        user.delete()
        return redirect('staff-list')

    return render(request, 'staff/delete_staff.html', {
        'user': user
    })

