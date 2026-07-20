from django.urls import path
from . import views

urlpatterns = [

    path(
        'create/',
        views.create_ticket,
        name='create-ticket'
    ),

    path(
        'my-tickets/',
        views.my_tickets,
        name='my-tickets'
    ),

    path(
        'ticket/<int:ticket_id>/',
        views.ticket_detail,
        name='ticket-detail'
    ),

    path(
        'it-dashboard/',
        views.it_ticket_dashboard,
        name='it-ticket-dashboard'
    ),

    path(
        'assign/<int:ticket_id>/',
        views.assign_ticket,
        name='assign-ticket'
    ),

    path(
        'status/<int:ticket_id>/<str:status>/',
        views.update_ticket_status,
        name='update-ticket-status'
    ),

    path(
    'reopen/<int:ticket_id>/',
    views.reopen_ticket,
    name='reopen-ticket'
    ),

    path(
    'categories/',
    views.category_list,
    name='category-list'
),

path(
    'categories/create/',
    views.create_category,
    name='create-category'
),

path(
    'categories/<int:category_id>/edit/',
    views.edit_category,
    name='edit-category'
),

path(
    'categories/<int:category_id>/delete/',
    views.delete_category,
    name='delete-category'
),

path(
    'records/',
    views.ticket_records,
    name='ticket-records'
),
]