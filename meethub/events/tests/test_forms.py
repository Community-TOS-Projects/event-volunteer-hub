from django.test import TestCase
from tinymce.widgets import TinyMCE

from django.contrib.auth import get_user_model
from meethub.events.forms import EventForm
from meethub.events.models import (
    Category,
    Event,
    EVENT_NAME_MAX_LENGTH,
    EVENT_VENUE_MAX_LENGTH,
)

User = get_user_model()


class EventFormTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Technology', description='This is the future')
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
            is_client=False,
        )
        Event.objects.create(
            name='Party Outside',
            details='This party is gonna be banging again',
            venue='Mapo Hall',
            date='2018-05-18',
            start_time='12:25:00',
            end_time='13:25:00',
            category=self.category,
            creator=self.user,
            capacity=100,
        )

    def test_event_form_invalid(self):
        form = EventForm(data={
            'name': '',
            'details': '',
            'venue': 'Mapo Hall',
            'date': '2018-05-18',
            'start_time': '12:25:00',
            'end_time': '13:25:00',
            'category': 'category',
            'capacity': 100,
        })
        self.assertFalse(form.is_valid())

    def test_name_and_venue_limits_match_model_fields(self):
        name_limit = Event._meta.get_field('name').max_length
        venue_limit = Event._meta.get_field('venue').max_length
        self.assertEqual(name_limit, EVENT_NAME_MAX_LENGTH)
        self.assertEqual(venue_limit, EVENT_VENUE_MAX_LENGTH)

        data = {
            'name': 'N' * name_limit,
            'details': 'A test event',
            'venue': 'V' * venue_limit,
            'date': '2018-05-18',
            'start_time': '12:25:00',
            'end_time': '13:25:00',
            'category': self.category.pk,
            'capacity': 100,
        }

        self.assertTrue(EventForm(data=data).is_valid())

        data['name'] += 'N'
        name_form = EventForm(data=data)
        self.assertFalse(name_form.is_valid())
        self.assertIn('name', name_form.errors)

        data['name'] = 'N' * name_limit
        data['venue'] += 'V'
        venue_form = EventForm(data=data)
        self.assertFalse(venue_form.is_valid())
        self.assertIn('venue', venue_form.errors)

    def test_details_limit_is_validated(self):
        form = EventForm(data={
            'name': 'Party Outside',
            'details': 'x' * 1001,
            'venue': 'Mapo Hall',
            'date': '2018-05-18',
            'start_time': '12:25:00',
            'end_time': '13:25:00',
            'category': self.category.pk,
            'capacity': 100,
        })

        self.assertFalse(form.is_valid())
        self.assertIn('details', form.errors)

    def test_capacity_must_be_at_least_one_when_provided(self):
        form = EventForm(data={
            'name': 'Party Outside',
            'details': 'A valid event description',
            'venue': 'Mapo Hall',
            'date': '2018-05-18',
            'start_time': '12:25:00',
            'end_time': '13:25:00',
            'category': self.category.pk,
            'capacity': 0,
        })

        self.assertFalse(form.is_valid())
        self.assertIn('capacity', form.errors)

    def test_event_form_exposes_field_limits(self):
        form = EventForm()

        self.assertEqual(form.fields['name'].widget.attrs['maxlength'], str(EVENT_NAME_MAX_LENGTH))
        self.assertEqual(form.fields['venue'].widget.attrs['maxlength'], str(EVENT_VENUE_MAX_LENGTH))
        self.assertIsInstance(form.fields['details'].widget, TinyMCE)
        self.assertEqual(form.fields['capacity'].widget.attrs['min'], 1)

    def test_title_limit_applies_to_the_stored_value(self):
        data = {
            'name': '<b>' + ('T' * 45) + '</b>',
            'details': 'Descripción de un evento',
            'venue': 'Mapo Hall',
            'date': '2018-05-18',
            'start_time': '12:25:00',
            'end_time': '13:25:00',
            'category': self.category.pk,
            'capacity': 100,
        }

        form = EventForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertEqual(
            form.errors['name'],
            [f'Event title cannot exceed {EVENT_NAME_MAX_LENGTH} characters.'],
        )

    def test_description_editor_and_non_english_text_remain_supported(self):
        form = EventForm()
        self.assertIsInstance(form.fields['details'].widget, TinyMCE)

        data = {
            'name': 'Community Gathering',
            'details': '<p>Descripción de un evento</p>',
            'venue': 'Mapo Hall',
            'date': '2018-05-18',
            'start_time': '12:25:00',
            'end_time': '13:25:00',
            'category': self.category.pk,
            'capacity': 100,
        }
        form = EventForm(data=data)

        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data['details'], data['details'])

    def test_event_form_date_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['date'].label is None or form.fields['date'].label == 'Date')

    def test_event_form_date_field_help_text(self):
        form = EventForm()
        self.assertEqual(form.fields['date'].help_text, 'Please use the following format: <em>YYYY-MM-DD</em>.')

    def test_event_form_start_time_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['start_time'].label is None or form.fields['start_time'].label == 'Start time')
 
    def test_event_form_start_time_field_help_text(self):
        form = EventForm()
        self.assertEqual(form.fields['start_time'].help_text, 'Please use the following format: <em>HH:MM:SS<em>')

    def test_event_form_end_time_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['end_time'].label is None or form.fields['end_time'].label == 'End time')

    def test_event_form_end_time_field_help_text(self):
        form = EventForm()
        self.assertEqual(form.fields['end_time'].help_text, 'Please use the following format: <em>HH:MM:SS<em>')

    def test_event_form_name_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['name'].label is None or form.fields['name'].label == 'Name')

    def test_event_form_details_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['details'].label is None or form.fields['details'].label == 'Details')

    def test_event_form_venue_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['venue'].label is None or form.fields['venue'].label == 'Venue')

    def test_event_form_category_field_label(self):
        form = EventForm()
        self.assertTrue(form.fields['category'].label is None or form.fields['category'].label == 'Category')




















