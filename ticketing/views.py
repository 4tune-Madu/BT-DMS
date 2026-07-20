from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .utils import is_it_staff
from notifications.models import Notification
from accounts.models import User
from .models import (
    Ticket,
    TicketComment,
    TicketHistory,
)
from notifications.utils import push_notification
from .forms import (
    TicketForm,
    TicketCommentForm
)

@login_required
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.department = request.user.department
            ticket.save()

            it_users = User.objects.filter(
                department__slug='it-department'
            )

            for user in it_users:
                Notification.objects.create(
                    user=user,
                    ticket=ticket,
                    notification_type='TICKET',
                    title="New Ticket Submitted",
                    message=f"{ticket.title} reported by {request.user.email}"
                )

                push_notification(
                    ticket.created_by,
                    "Ticket Assigned",
                    "Your ticket has been assigned."
                )

            return redirect('my-tickets')

    else:
        form = TicketForm()

    return render(
        request,
        'ticketing/create_ticket.html',
        {'form': form}
    )

@login_required
def my_tickets(request):

    tickets = Ticket.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'ticketing/my_tickets.html',
        {'tickets': tickets}
    )

@login_required
def ticket_detail(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    # Admin can view everything
    if request.user.is_superuser:
        pass

    # IT can view everything
    elif (
        request.user.department and
        request.user.department.name == "IT department"
    ):
        pass

    # Normal users can only view their own tickets
    elif ticket.created_by != request.user:
        return HttpResponseForbidden(
            "You do not have permission to view this ticket."
        )

    comment_form = TicketCommentForm()

    if request.method == "POST":

        comment_form = TicketCommentForm(request.POST)

        if comment_form.is_valid():

            comment = comment_form.save(commit=False)

            comment.ticket = ticket
            comment.user = request.user

            comment.save()

            return redirect(
                'ticket-detail',
                ticket_id=ticket.id
            )

    return render(
        request,
        'ticketing/ticket_detail.html',
        {
            'ticket': ticket,
            'comment_form': comment_form,
            'is_it_staff': is_it_staff(request.user),
        }
    )


def is_it_staff(user):

    return (
        user.is_authenticated and
        user.department and
        user.department.name.strip().lower() == "it department"
    )

@login_required
def it_ticket_dashboard(request):

    if not is_it_staff(request.user):
        return redirect('dashboard')

    tickets = Ticket.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'ticketing/it_dashboard.html',
        {'tickets': tickets}
    )

@login_required
def assign_ticket(request, ticket_id):
    if not is_it_staff(request.user):
        return redirect('dashboard')

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    ticket.assigned_to = request.user
    ticket.save()

    Notification.objects.create(
        user=request.user,
        ticket=ticket,
        notification_type='TICKET',
        title="Ticket Assigned",
        message=f"You were assigned: {ticket.title}"
    )

    push_notification(
        ticket.created_by,
        "Ticket Assigned",
        "Your ticket has been assigned."
    )

    Notification.objects.create(
        user=ticket.created_by,
        ticket=ticket,
        notification_type='TICKET',
        title="Ticket Assigned",
        message="Your ticket has been assigned."
    )

    push_notification(
        ticket.created_by,
        "Ticket Assigned",
        "Your ticket has been assigned."
    )

    return redirect(
        'ticket-detail',
        ticket_id=ticket.id
    )

@login_required
def update_ticket_status(
    request,
    ticket_id,
    status
):

    if not is_it_staff(request.user):
        return redirect('dashboard')

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    old_status = ticket.status

    ticket.status = status
    ticket.save()

    Notification.objects.create(
        user=ticket.created_by,
        ticket=ticket,
        notification_type='TICKET',
        title="Ticket Status Updated",
        message=f"{ticket.title} is now {ticket.get_status_display()}"
    ) 

    push_notification(
         ticket.created_by,
         "Ticket Status Updated",
         f"{ticket.title} is now {ticket.get_status_display()}"
    )

    TicketHistory.objects.create(
        ticket=ticket,
        changed_by=request.user,
        old_status=old_status,
        new_status=status
    )

    Notification.objects.create(
        user=ticket.created_by,
        ticket=ticket,
        notification_type='TICKET',
        title="Ticket Status Updated",
        message=f"Ticket status changed to {status}"
    )

    push_notification(
        ticket.created_by,
        "Ticket Status Updated",
        f"{ticket.title} is now {ticket.get_status_display()}"
    )

    return redirect(
        'ticket-detail',
        ticket_id=ticket.id
    )

from .forms import ReopenTicketForm

@login_required
def reopen_ticket(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    if ticket.created_by != request.user:
        return redirect('my-tickets')

    if request.method == "POST":

        form = ReopenTicketForm(request.POST)

        if form.is_valid():

            old_status = ticket.status

            ticket.status = "REOPENED"
            ticket.save()

            if ticket.assigned_to:

                Notification.objects.create(
                    user=ticket.assigned_to,
                    ticket=ticket,
                    notification_type='TICKET',
                    title="Ticket Reopened",
                    message=f"{ticket.title} has been reopened"
                )

                push_notification(
                    ticket.assigned_to,
                    "Ticket Reopened",
                    f"{ticket.title} has been reopened"
                )

            TicketHistory.objects.create(
                ticket=ticket,
                changed_by=request.user,
                old_status=old_status,
                new_status="REOPENED"
            )

            comment_text = form.cleaned_data.get('comment')

            if comment_text:

                TicketComment.objects.create(
                    ticket=ticket,
                    user=request.user,
                    message=f"[REOPENED] {comment_text}",
                    comment_type='REOPENED'
                )

            return redirect(
                'ticket-detail',
                ticket_id=ticket.id
            )

    else:

        form = ReopenTicketForm()

    return render(
        request,
        'ticketing/reopen_ticket.html',
        {
            'ticket': ticket,
            'form': form
        }
    )


from .models import TicketCategory
from .forms import TicketCategoryForm
from .utils import is_it_staff

@login_required
def category_list(request):

    if not (
        request.user.is_superuser or
        is_it_staff(request.user)
    ):
        return redirect('dashboard')

    categories = TicketCategory.objects.all()

    return render(
        request,
        'ticketing/category_list.html',
        {
            'categories': categories
        }
    )

@login_required
def create_category(request):

    if not (
        request.user.is_superuser or
        is_it_staff(request.user)
    ):
        return redirect('dashboard')

    if request.method == 'POST':

        form = TicketCategoryForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                'category-list'
            )

    else:

        form = TicketCategoryForm()

    return render(
        request,
        'ticketing/create_category.html',
        {
            'form': form
        }
    )

@login_required
def edit_category(request, category_id):

    if not (
        request.user.is_superuser or
        is_it_staff(request.user)
    ):
        return redirect('dashboard')

    category = get_object_or_404(
        TicketCategory,
        id=category_id
    )

    if request.method == 'POST':

        form = TicketCategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            form.save()

            return redirect(
                'category-list'
            )

    else:

        form = TicketCategoryForm(
            instance=category
        )

    return render(
        request,
        'ticketing/edit_category.html',
        {
            'form': form,
            'category': category
        }
    )

@login_required
def delete_category(request, category_id):

    if not (
        request.user.is_superuser or
        is_it_staff(request.user)
    ):
        return redirect('dashboard')

    category = get_object_or_404(
        TicketCategory,
        id=category_id
    )

    if request.method == 'POST':

        category.delete()

        return redirect(
            'category-list'
        )

    return render(
        request,
        'ticketing/delete_category.html',
        {
            'category': category
        }
    )



from django.db.models import Q
from django.utils import timezone

@login_required
def ticket_records(request):

    if not (
        request.user.is_superuser or
        is_it_staff(request.user)
    ):
        return redirect('dashboard')

    now = timezone.now()

    total_tickets = Ticket.objects.count()

    resolved_closed = Ticket.objects.filter(
        Q(status='RESOLVED') |
        Q(status='CLOSED')
    ).count()

    tickets_this_month = Ticket.objects.filter(
        created_at__year=now.year,
        created_at__month=now.month
    ).count()

    tickets = Ticket.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'ticketing/ticket_records.html',
        {
            'tickets': tickets,
            'total_tickets': total_tickets,
            'resolved_closed': resolved_closed,
            'tickets_this_month': tickets_this_month,
        }
    )