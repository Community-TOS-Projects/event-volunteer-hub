from django import forms
from django.forms import ValidationError
from django.utils.html import strip_tags

from meethub.events.models import (
    Category,
    Event,
    EVENT_NAME_MAX_LENGTH,
    EVENT_VENUE_MAX_LENGTH,
)

import html

DETAILS_MAX_LENGTH = 1000

class EventFilterForm(forms.Form):
    search = forms.CharField(
        required=False,
        label='Search',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search events',
        }),
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.order_by('name'),
        required=False,
        empty_label='All categories',
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    date = forms.DateField(
        required=False,
        label='Date',
        input_formats=['%Y-%m-%d'],
        widget=forms.DateInput(
            attrs={'class': 'form-control', 'type': 'date'},
            format='%Y-%m-%d',
        ),
    )
    venue = forms.CharField(
        required=False,
        label='Venue',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Filter by venue',
        }),
    )


class EventForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Select a category",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    capacity = forms.IntegerField(
        required=False,
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )

    start_time = forms.TimeField(
        help_text='Please use the following format: <em>HH:MM:SS<em>',
        input_formats=['%I:%M %p', '%H:%M', '%H:%M:%S'],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'datetimepicker2',
            'data-td-target': '#datetimepicker2'
        })
    )
    end_time = forms.TimeField(
        help_text='Please use the following format: <em>HH:MM:SS<em>',
        input_formats=['%I:%M %p', '%H:%M', '%H:%M:%S'],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'datetimepicker3',
            'data-td-target': '#datetimepicker3'
        })
    )
 
    date = forms.DateField(
        help_text='Please use the following format: <em>YYYY-MM-DD</em>.',
        input_formats=['%m/%d/%Y', '%Y-%m-%d'],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'datetimepicker1',
            'data-td-target': '#datetimepicker1'
        })
    )

    def clean_details(self):
        details = self.cleaned_data['details']
        plain_text = html.unescape(strip_tags(details))
        plain_text = plain_text.replace('\r\n', '\n').strip()

        if len(plain_text) > DETAILS_MAX_LENGTH:
            raise ValidationError(
                f'Event details cannot exceed {DETAILS_MAX_LENGTH} characters. '
                f'You entered {len(plain_text)} characters.'
            )
        return details

    class Meta:
        model = Event
        fields = ('category', 'name', 'details', 'venue', 'start_time', 'end_time', 'date', 'capacity')
        error_messages = {
            'name': {
                'max_length': f'Event title cannot exceed {EVENT_NAME_MAX_LENGTH} characters.'
            },
            'venue': {
                'max_length': f'Event venue cannot exceed {EVENT_VENUE_MAX_LENGTH} characters.'
            },
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'maxlength': EVENT_NAME_MAX_LENGTH,
            }),
            'venue': forms.TextInput(attrs={
                'class': 'form-control',
                'maxlength': EVENT_VENUE_MAX_LENGTH,
            }),
            'date': forms.TextInput(attrs={'class': 'form-control'}),
        }

