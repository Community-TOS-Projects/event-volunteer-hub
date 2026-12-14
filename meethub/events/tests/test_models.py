from datetime import date, datetime, time

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from meethub.accounts.models import Account
from meethub.events.factories import EventFactory
from meethub.events.models import (
    Attendance,
    Category,
    Event,
    EVENT_VENUE_MAX_LENGTH,
    Organization,
    Shift,
)


class EventModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.account = Account.objects.create_user(
            email='iyanu@gmail.com',
            password='secret123',
            first_name='Iyanu',
            last_name='Ajao',
        )
        cls.category = Category.objects.create(name='Technology', description='This is the future')
        cls.event = Event.objects.create(
            name='Party Outside',
            details='This party is gonna be banging again',
            venue='Mapo Hall',
            date=date(2018, 5, 18),
            start_time=time(9, 25),
            end_time=time(14, 25),
            category=cls.category,
            creator=cls.account,
            capacity=100,
        )

    def test_name_label(self):
        field_label = self.event._meta.get_field('name').verbose_name
        self.assertEqual(field_label, 'name')

    def test_details_label(self):
        field_label = self.event._meta.get_field('details').verbose_name
        self.assertEqual(field_label, 'details')

    def test_venue_label(self):
        field_label = self.event._meta.get_field('venue').verbose_name
        self.assertEqual(field_label, 'venue')

    def test_date_label(self):
        field_label = self.event._meta.get_field('date').verbose_name
        self.assertEqual(field_label, 'date')

    def test_start_time_label(self):
        field_label = self.event._meta.get_field('start_time').verbose_name
        self.assertEqual(field_label, 'start time')

    def test_end_time_label(self):
        field_label = self.event._meta.get_field('end_time').verbose_name
        self.assertEqual(field_label, 'end time')

    def test_event_end_time_must_follow_start_time(self):
        event = Event(
            name='Invalid Event Time',
            details='End time equals start time',
            venue='Mapo Hall',
            date=date(2018, 5, 18),
            start_time=time(12, 0),
            end_time=time(12, 0),
            category=self.category,
            creator=self.account,
            capacity=100,
        )

        with self.assertRaises(ValidationError) as error:
            event.save()

        self.assertIn('end_time', error.exception.message_dict)

    def test_name_max_length(self):
        max_length = self.event._meta.get_field('name').max_length
        self.assertEqual(max_length, 50)

    def test_venue_max_length(self):
        max_length = self.event._meta.get_field('venue').max_length
        self.assertEqual(max_length, EVENT_VENUE_MAX_LENGTH)

    def test_event_object_name(self):
        self.assertEqual(str(self.event), 'Party Outside')

    def test_get_absolute_url(self):
        self.assertTrue(self.event.get_absolute_url().startswith('/events/'))

    def test_get_absolute_url_not_none(self):
        self.assertIsNotNone(self.event.get_absolute_url())

    def test_get_number_of_attendees(self):
        self.assertEqual(self.event.get_number_of_attendees(), 0)

    def test_event_factory_uses_current_time_fields(self):
        event = EventFactory.build()
        self.assertEqual(event.start_time, time(9, 0))
        self.assertEqual(event.end_time, time(10, 0))

    def test_get_comments_number(self):
        self.assertEqual(self.event.get_comments_number(), 0)

    def test_verbose_name_plural(self):
        self.assertEqual(str(Event._meta.verbose_name_plural), 'events')


class CategoryModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name='Technology', description='This is the future')

    def test_category_object_name(self):
        self.assertEqual(str(self.category), 'Technology')

    def test_category_verbose_name_plural(self):
        self.assertEqual(str(Category._meta.verbose_name_plural), 'categories')


class OrganizationModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.organization = Organization.objects.create(
            name='Tech Corp',
            description='A technology company',
            website='https://www.techcorp.com',
            contact_email='contact@techcorp.com',
        )

    def test_organization_object_name(self):
        self.assertEqual(str(self.organization), 'Tech Corp')

    def test_organization_verbose_name_plural(self):
        self.assertEqual(str(Organization._meta.verbose_name_plural), 'organizations')

    def test_organization_fields(self):
        self.assertEqual(self.organization.description, 'A technology company')
        self.assertEqual(self.organization.website, 'https://www.techcorp.com')
        self.assertEqual(self.organization.contact_email, 'contact@techcorp.com')
 
    def test_organization_timestamps(self):
        self.assertIsNotNone(self.organization.created_at)
        self.assertIsNotNone(self.organization.updated_at)

class AttendanceModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user = Account.objects.create_user(
            email='iyanu@example.com',
            password='secret123',
            first_name='Iyanu',
            last_name='Ajao',
        )
        cls.category = Category.objects.create(name='Technology', description='This is the future')
        cls.event = Event.objects.create(
            name='Tech Conference',
            details='A conference for tech enthusiasts',
            venue='Convention Center',
            date=date(2023, 6, 1),
            start_time=time(9, 0),
            end_time=time(17, 0),
            category=cls.category,
            creator=cls.user,
            capacity=100,
        )
        cls.shift = Shift.objects.create(
            event=cls.event,
            name='Morning Shift',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 9, 0, 0)),
            end_time=timezone.make_aware(datetime(2023, 6, 1, 17, 0, 0)),
            description='Morning shift for attendees',
            capacity=5,
        )
        cls.attendance = Attendance.objects.create(
            user=cls.user,
            event=cls.event,
            shift=cls.shift,
            status='pending',
            hours_recorded=8,
        )

    def test_attendance_object_name(self):
        expected_object_name = (
            f"{self.user} - {self.shift.start_time.strftime('%Y-%m-%d %H:%M')} - {self.attendance.get_status_display()}"
        )
        self.assertEqual(str(self.attendance), expected_object_name)

    def test_attendance_verbose_name_plural(self):
        self.assertEqual(str(Attendance._meta.verbose_name_plural), 'attendances')

    def test_shift_name_and_capacity(self):
        self.assertEqual(str(self.shift), 'Morning Shift')
        self.assertEqual(self.shift.capacity, 5)

    def test_shift_within_event_time_range(self):
        event = Event.objects.create(
            name='Shift Validation Event',
            details='Validating shift bounds',
            venue='Convention Center',
            date=date(2023, 6, 1),
            start_time=time(9, 0),
            end_time=time(17, 0),
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        shift = Shift(
            event=event,
            name='Within Event',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 10, 0, 0)),
            end_time=timezone.make_aware(datetime(2023, 6, 1, 16, 0, 0)),
            description='Valid event shift',
            capacity=5,
        )
        shift.full_clean()

    def test_shift_cannot_exceed_event_time_range(self):
        shift = Shift(
            event=self.event,
            name='Outside Event',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 8, 0, 0)),
            end_time=timezone.make_aware(datetime(2023, 6, 1, 18, 0, 0)),
            capacity=5,
        )
        with self.assertRaises(ValidationError) as error:
            shift.save()

        self.assertIn('start_time', error.exception.message_dict)
        self.assertIn('end_time', error.exception.message_dict)

    def test_shifts_for_same_event_cannot_overlap(self):
        shift = Shift(
            event=self.event,
            name='Overlapping Shift',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 10, 0, 0)),
            end_time=timezone.make_aware(datetime(2023, 6, 1, 11, 0, 0)),
            capacity=2,
        )

        with self.assertRaises(ValidationError) as error:
            shift.save()

        self.assertIn('start_time', error.exception.message_dict)

    def test_adjacent_shifts_do_not_overlap(self):
        event = Event.objects.create(
            name='Adjacent Shift Event',
            details='Shifts meet at a boundary',
            venue='Convention Center',
            date=date(2023, 6, 1),
            start_time=time(9, 0),
            end_time=time(17, 0),
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        Shift.objects.create(
            event=event,
            name='Morning Shift',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 9, 0, 0)),
            end_time=timezone.make_aware(datetime(2023, 6, 1, 12, 0, 0)),
            description='Morning coverage',
            capacity=2,
        )
        afternoon_shift = Shift.objects.create(
            event=event,
            name='Afternoon Shift',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 12, 0, 0)),
            end_time=timezone.make_aware(datetime(2023, 6, 1, 17, 0, 0)),
            description='Afternoon coverage',
            capacity=2,
        )

        self.assertEqual(afternoon_shift.event, event)

    def test_shift_cannot_cross_midnight(self):
        event = Event.objects.create(
            name='Late Event',
            details='A same-day event ending before midnight',
            venue='Convention Center',
            date=date(2023, 6, 1),
            start_time=time(20, 0),
            end_time=time(23, 59),
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        shift = Shift(
            event=event,
            name='Overnight Shift',
            start_time=timezone.make_aware(datetime(2023, 6, 1, 23, 30)),
            end_time=timezone.make_aware(datetime(2023, 6, 2, 0, 30)),
            capacity=2,
        )

        with self.assertRaises(ValidationError) as error:
            shift.save()

        self.assertIn('end_time', error.exception.message_dict)

    def test_timestamps(self):
        self.assertIsNotNone(self.attendance.created_at)
        self.assertIsNotNone(self.attendance.updated_at)

    def test_deleting_event_deletes_its_shifts(self):
        shift_id = self.shift.pk

        self.event.delete()

        self.assertFalse(Shift.objects.filter(pk=shift_id).exists())

    def test_deleting_event_deletes_its_attendance_records(self):
        attendance_id = self.attendance.pk

        self.event.delete()

        self.assertFalse(Attendance.objects.filter(pk=attendance_id).exists())

    def test_deleting_volunteer_deletes_their_attendance_records(self):
        volunteer = Account.objects.create_user(
            email='volunteer@example.com',
            password='secret123',
            first_name='Volunteer',
            last_name='Test',
        )
        attendance = Attendance.objects.create(
            user=volunteer,
            event=self.event,
            shift=self.shift,
            status=Attendance.StatusChoices.ATTENDED,
            hours_recorded=0,
        )
        attendance_id = attendance.pk

        volunteer.delete()

        self.assertFalse(Attendance.objects.filter(pk=attendance_id).exists())
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())

    def test_status_choices(self):
        event = Event.objects.create(
            name='Attendance Status Event',
            details='Testing attendance statuses',
            venue='Convention Center',
            date=date(2023, 6, 1),
            start_time=time(9, 0),
            end_time=time(17, 0),
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        for index, (status_value, _) in enumerate(Attendance.StatusChoices.choices):
            start_hour = 9 + (index * 2)
            shift = Shift.objects.create(
                event=event,
                name=f'{status_value} Shift',
                start_time=timezone.make_aware(datetime(2023, 6, 1, start_hour, 0, 0)),
                end_time=timezone.make_aware(datetime(2023, 6, 1, start_hour + 2, 0, 0)),
                description=f'{status_value} shift',
                capacity=5,
            )
            attendance = Attendance.objects.create(
                user=self.user,
                event=self.event,
                shift=shift,
                status=status_value,
                hours_recorded=5,
            )
            self.assertIn(attendance.status, [choice[0] for choice in Attendance.StatusChoices.choices])

        self.assertEqual(len([choice[0] for choice in Attendance.StatusChoices.choices]), 2)
