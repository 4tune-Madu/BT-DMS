from django import forms
from .models import Ticket, TicketComment, TicketCategory


class TicketForm(forms.ModelForm):

    class Meta:
        model = Ticket

        fields = [
            'title',
            'description',
            'category',
            'custom_category',
            'priority'
        ]

        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
        }


class TicketCommentForm(forms.ModelForm):

    class Meta:
        model = TicketComment
        fields = ['message']

        widgets = {
            'message': forms.Textarea(attrs={'rows': 3})
        }

class TicketCategoryForm(forms.ModelForm):

    class Meta:
        model = TicketCategory
        fields = ['name']

from django import forms

class ReopenTicketForm(forms.Form):

    comment = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                'rows': 4,
                'placeholder': 'Why are you reopening this ticket? (Optional)'
            }
        )
    )