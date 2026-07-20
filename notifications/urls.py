from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.notification_list,
        name='notifications'
    ),

    path(
        'read/<int:notification_id>/',
        views.mark_notification_read,
        name='mark-notification-read'
    ),


    path(
        'create/',
        views.create_announcement,
        name='create-announcement'
    ),

    path(
        '<int:announcement_id>/',
        views.announcement_detail,
        name='announcement-detail'
    ),

    path(
        'announcements/',
        views.announcement_list,
        name='announcement-list'
    ),

    path(
        '<int:announcement_id>/edit/',
        views.edit_announcement,
        name='edit-announcement'
    ),
    
    path(
        '<int:announcement_id>/delete/',
        views.delete_announcement,
        name='delete-announcement'
    ),

]