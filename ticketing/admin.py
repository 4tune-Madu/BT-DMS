from django.contrib import admin
from .models import (
    Ticket,
    TicketCategory,
    TicketComment,
    TicketHistory,
)

@admin.register(TicketCategory)
class TicketCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'created_by',
        'department',
        'priority',
        'status',
        'assigned_to',
        'created_at'
    )

    list_filter = (
        'status',
        'priority',
        'department'
    )

    search_fields = (
        'title',
        'description',
        'created_by__email'
    )

@admin.register(TicketComment)
class TicketCommentAdmin(admin.ModelAdmin):
    list_display = ('ticket', 'user', 'created_at')

@admin.register(TicketHistory)
class TicketHistoryAdmin(admin.ModelAdmin):
    list_display = ('ticket', 'changed_by', 'old_status', 'new_status', 'timestamp')

