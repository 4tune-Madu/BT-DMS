from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Notification


@login_required
def notification_list(request):

    notifications = request.user.notifications.order_by(
        '-created_at'
    )

    return render(
        request,
        'notifications/notification_list.html',
        {
            'notifications': notifications
        }
    )


@login_required
def mark_notification_read(
    request,
    notification_id
):

    notification = get_object_or_404(
        Notification,
        id=notification_id,
        user=request.user
    )

    notification.is_read = True
    notification.save()

    if notification.ticket:

        return redirect(
            'ticket-detail',
            ticket_id=notification.ticket.id
        )

    if notification.link:

        return redirect(notification.link)

    return redirect('notifications')


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .models import Announcement
from .forms import AnnouncementForm

from accounts.models import User
from notifications.models import Notification


@login_required
def create_announcement(request):

    if not request.user.is_superuser:
        return redirect('dashboard')

    if request.method == 'POST':

        form = AnnouncementForm(request.POST)

        if form.is_valid():

            announcement = form.save(commit=False)
            announcement.created_by = request.user
            announcement.save()

            # Department announcement
            if announcement.department:

                users = User.objects.filter(
                    department=announcement.department,
                    is_active=True
                )

            # Company-wide announcement
            else:

                users = User.objects.filter(
                    is_active=True
                )

            for user in users:

                Notification.objects.create(
                    user=user,
                    notification_type='ANNOUNCEMENT',
                    title=announcement.title,
                    message=announcement.message,
                    link=reverse(
                        'announcement-detail',
                        kwargs={
                            'announcement_id': announcement.id
                        }
                    )
                )

            return redirect('announcement-list')

    else:

        form = AnnouncementForm()

    return render(
        request,
        'notifications/create_announcement.html',
        {'form': form}
    )


from django.shortcuts import get_object_or_404


@login_required
def announcement_detail(request, announcement_id):

    announcement = get_object_or_404(
        Announcement,
        id=announcement_id
    )

    return render(
        request,
        'notifications/announcement_detail.html',
        {
            'announcement': announcement
        }
    )

@login_required
def announcement_list(request):

    if not request.user.is_superuser:
        return redirect('dashboard')

    announcements = Announcement.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'notifications/announcement_list.html',
        {
            'announcements': announcements
        }
    ) 


from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)
from django.contrib.auth.decorators import login_required

from .models import Announcement
from .forms import AnnouncementForm


@login_required
def edit_announcement(
    request,
    announcement_id
):

    if not request.user.is_superuser:
        return redirect('dashboard')

    announcement = get_object_or_404(
        Announcement,
        id=announcement_id
    )

    if request.method == 'POST':

        form = AnnouncementForm(
            request.POST,
            instance=announcement
        )

        if form.is_valid():

            form.save()

            return redirect(
                'announcement-list'
            )

    else:

        form = AnnouncementForm(
            instance=announcement
        )

    return render(
        request,
        'notifications/edit_announcement.html',
        {
            'form': form,
            'announcement': announcement
        }
    )


@login_required
def delete_announcement(
    request,
    announcement_id
):

    if not request.user.is_superuser:
        return redirect('dashboard')

    announcement = get_object_or_404(
        Announcement,
        id=announcement_id
    )

    if request.method == 'POST':

        announcement.delete()

        return redirect(
            'announcement-list'
        )

    return render(
        request,
        'notifications/delete_announcement.html',
        {
            'announcement': announcement
        }
    )

