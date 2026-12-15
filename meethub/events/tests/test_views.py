from datetime import datetime, timedelta, time
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from meethub.comments.models import Comment
from meethub.comments.forms import CommentForm

from meethub.events.models import Category, Event, EVENT_VENUE_MAX_LENGTH

User = get_user_model()


class EventListViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        self.user.save()

        self.category = Category.objects.create(name='Technology', description='This is the future')

        number_of_events = 15
        for event_num in range(number_of_events):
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

    def test_view_url_exists_at_desired_location(self):
        self.client.login(email=self.user.email, password='12345')
        resp = self.client.get('')

        # Check the user is logged in
        self.assertEqual(str(resp.context['user']), 'User Iyanu')

        # Check that we got a response 'success'
        self.assertEqual(resp.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email=self.user.email, password='12345')
        resp = self.client.get(reverse('events:event-list'))
        self.assertEqual(resp.status_code, 200)

    def test_view_uses_correct_template(self):
        self.client.login(email=self.user.email, password='12345')
        resp = self.client.get(reverse('events:event-list'))
        self.assertEqual(resp.status_code, 200)
        self.assertTemplateUsed(resp, 'events/list_of_events.html')
        self.assertContains(resp, 'Hide completed')

    def test_pagination_is_ten(self):
        self.client.login(email=self.user.email, password='12345')
        resp = self.client.get(reverse('events:event-list'))
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('is_paginated' in resp.context)
        self.assertTrue(resp.context['is_paginated'] == True)
        self.assertTrue(len(resp.context['events']) == 10)

    def test_list_all_events_on_second_page(self):
        self.client.login(email=self.user.email, password='12345')
        resp = self.client.get(reverse('events:event-list') + '?page=2')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('is_paginated' in resp.context)
        self.assertTrue(resp.context['is_paginated'] == True)
        self.assertTrue(len(resp.context['events']) == 5)

    def test_search_filters_events_by_name(self):
        Event.objects.create(
            name='Community Cleanup',
            details='Help clean the neighborhood',
            venue='Central Park',
            date='2018-06-01',
            start_time='12:25:00',
            end_time='13:25:00',
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        self.client.login(username='iyanu@gmail.com', password='12345')

        response = self.client.get(reverse('events:event-list'), {'search': 'cleanup'})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['events']), [
            Event.objects.get(name='Community Cleanup'),
        ])

    def test_category_date_and_venue_filters_can_be_combined(self):
        category = Category.objects.create(name='Arts', description='Arts events')
        matching_event = Event.objects.create(
            name='Community Cleanup',
            details='Help clean the neighborhood',
            venue='Central Park',
            date='2018-06-01',
            start_time='12:25:00',
            end_time='13:25:00',
            category=category,
            creator=self.user,
            capacity=100,
        )
        self.client.login(username='iyanu@gmail.com', password='12345')

        response = self.client.get(reverse('events:event-list'), {
            'category': category.pk,
            'date': '2018-06-01',
            'venue': 'central',
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['events']), [matching_event])

    def test_pagination_preserves_active_filters(self):
        self.client.login(username='iyanu@gmail.com', password='12345')

        response = self.client.get(reverse('events:event-list'), {
            'search': 'Party',
            'page': 2,
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['events']), 5)
        self.assertEqual(response.context['pagination_querystring'], 'search=Party')
        self.assertContains(response, 'search=Party')
        self.assertContains(response, 'page=1')

    def test_invalid_date_filter_displays_validation_error(self):
        self.client.login(username='iyanu@gmail.com', password='12345')

        response = self.client.get(reverse('events:event-list'), {'date': 'not-a-date'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please correct the invalid filter values.')

    def test_hide_completed_filters_events_by_date_and_end_time(self):
        now = timezone.make_aware(datetime(2026, 12, 7, 12, 0))
        category = Category.objects.get(name='Technology')
        event_data = {
            'details': 'A test event',
            'venue': 'Mapo Hall',
            'category': category,
            'creator': self.user,
            'capacity': 100,
            'start_time': time(9, 0),
        }
        completed_today = Event.objects.create(
            name='Completed today',
            date=now.date(),
            end_time=time(11, 0),
            **event_data,
        )
        upcoming_today = Event.objects.create(
            name='Upcoming today',
            date=now.date(),
            end_time=time(13, 0),
            **event_data,
        )
        upcoming_tomorrow = Event.objects.create(
            name='Upcoming tomorrow',
            date=now.date() + timedelta(days=1),
            end_time=time(11, 0),
            **event_data,
        )

        self.client.login(username=self.user.email, password='12345')
        with patch('meethub.events.views.timezone.localtime', return_value=now):
            response = self.client.get(
                reverse('events:event-list'),
                {'hide_completed': '1'},
            )

        self.assertEqual(
            set(response.context['events']),
            {upcoming_today, upcoming_tomorrow},
        )
        self.assertNotIn(completed_today, response.context['events'])

    def test_search_form_preserves_hide_completed_filter(self):
        now = timezone.make_aware(datetime(2026, 12, 7, 12, 0))
        category = Category.objects.get(name='Technology')
        event_data = {
            'details': 'A test event',
            'venue': 'Mapo Hall',
            'category': category,
            'creator': self.user,
            'capacity': 100,
            'start_time': time(9, 0),
        }
        completed_event = Event.objects.create(
            name='Community status event',
            date=now.date(),
            end_time=time(11, 0),
            **event_data,
        )
        upcoming_event = Event.objects.create(
            name='Community status event',
            date=now.date(),
            end_time=time(13, 0),
            **event_data,
        )

        self.client.login(username=self.user.email, password='12345')
        with patch('meethub.events.views.timezone.localtime', return_value=now):
            response = self.client.get(
                reverse('events:event-list'),
                {'hide_completed': '1', 'search': 'Community'},
            )

        self.assertContains(response, '<input type="hidden" name="hide_completed" value="1">')
        self.assertEqual(list(response.context['events']), [upcoming_event])
        self.assertNotIn(completed_event, response.context['events'])

    def test_hide_completed_control_and_pagination_preserve_filter(self):
        now = timezone.make_aware(datetime(2026, 12, 7, 12, 0))
        category = Category.objects.get(name='Technology')
        for event_num in range(11):
            Event.objects.create(
                name=f'Upcoming event {event_num}',
                details='A test event',
                venue='Mapo Hall',
                date=now.date() + timedelta(days=1),
                start_time=time(9, 0),
                end_time=time(10, 0),
                category=category,
                creator=self.user,
                capacity=100,
            )

        self.client.login(username=self.user.email, password='12345')
        with patch('meethub.events.views.timezone.localtime', return_value=now):
            response = self.client.get(
                reverse('events:event-list'),
                {'hide_completed': '1'},
            )

        self.assertContains(response, 'Show completed')
        self.assertContains(response, '?page=2&amp;hide_completed=1')


class EventDetailViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        self.attendee = User.objects.create_user(
            email='tobi@gmail.com',
            password='56789',
            first_name='Tobi',
            last_name='User',
        )
        self.attendee.save()
        self.user.save()
        self.category = Category.objects.create(name='Technology', description='This is the future')
        self.event = Event.objects.create(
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

    def test_detail_of_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(self.event.get_absolute_url())

        # Check the user is logged in
        self.assertEqual(str(response.context['user']), 'User Iyanu')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/detail.html')

    def test_name_of_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(self.event.get_absolute_url())
        self.assertContains(response, self.event.name, html=True)

    def test_details_of_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(self.event.get_absolute_url())
        self.assertContains(response, self.event.details, html=True)

    def test_category_of_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(self.category, self.event.category)

    def test_creator_of_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(self.event.get_absolute_url())
        self.assertContains(response, self.event.creator.get_fullname())

    def test_list_attendees_for_a_detail_event(self):
        self.event.attendees.add(self.attendee)
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['attending'])
        self.assertContains(response, self.attendee.get_fullname())
 
    def test_list_of_comments_for_a_detail_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['comments']), self.event.comments.all().count())

    def test_comment_form_on_event_detail_page(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['form'])

    def test_create_comment_form_displays_comment_on_event_detail_page(self):
        self.client.login(email=self.user.email, password='12345')
        comment = Comment.objects.create(comment='Wow, how far', created_by=self.user, event=self.event)
        response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Wow')

    def test_valid_create_comment_form_on_event_detail_page_can_post_comment(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(self.event.get_absolute_url(),
                            data={'comment': 'Wow, how far tobi'})
        new_response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(new_response.status_code, 200)
        self.assertEqual(Comment.objects.last().comment, 'Wow, how far tobi')


class EventCreateViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        self.attendee = User.objects.create_user(
            email='tobi@gmail.com',
            password='56789',
            first_name='Tobi',
            last_name='User',
        )
        self.attendee.save()
        self.user.save()
        self.category = Category.objects.create(name='Technology', description='This is the future')
        self.event = Event.objects.create(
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

    def test_create_event_url_exists_at_desired_location(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get('/events/new/')

        # Check the user is logged in
        self.assertEqual(str(response.context['user']), 'User Iyanu')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-create'))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/create_form.html')

    def test_event_form_is_on_create_event_page(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-create'))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['form'])

    def test_create_event_form_displays_event_on_event_detail_page(self):
        self.client.login(email=self.user.email, password='12345')
        event = Event.objects.create(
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
        response = self.client.get(event.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'party is gonna')

    def test_valid_create_event_form_on_can_post_event(self):
        self.client.login(email=self.user.email, password='12345')
        initial_event_count = Event.objects.count()
        response = self.client.post(
            reverse('events:event-create'),
            data={
                'name': 'Party Outside',
                'details': 'This party is gonna be banging again',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )
        self.assertRedirects(response, reverse('events:event-detail', kwargs={'pk': Event.objects.latest('pk').pk}))
        self.assertEqual(Event.objects.count(), initial_event_count + 1)
        created_event = Event.objects.latest('pk')
        self.assertEqual(created_event.details, 'This party is gonna be banging again')
        self.assertEqual(created_event.capacity, 100)

    def test_create_event_accepts_title_at_character_limit(self):
        self.client.login(email=self.user.email, password='12345')
        title = 'T' * Event._meta.get_field('name').max_length
        response = self.client.post(
            reverse('events:event-create'),
            data={
                'name': title,
                'details': 'A test event',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )

        created_event = Event.objects.get(name=title)
        self.assertRedirects(response, created_event.get_absolute_url())
        self.assertEqual(created_event.creator, self.user)

    def test_create_event_rejects_title_above_limit_with_clear_error(self):
        self.client.login(email=self.user.email, password='12345')
        original_count = Event.objects.count()
        title_limit = Event._meta.get_field('name').max_length
        response = self.client.post(
            reverse('events:event-create'),
            data={
                'name': 'T' * (title_limit + 1),
                'details': 'A test event',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'Event title cannot exceed {title_limit} characters.',
        )
        self.assertEqual(Event.objects.count(), original_count)

    def test_create_event_page_displays_required_capacity_field(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-create'))

        self.assertContains(response, 'name="capacity"')

    def test_create_event_without_capacity_shows_validation_error(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(
            reverse('events:event-create'),
            data={
                'name': 'Party Outside',
                'details': 'This party is gonna be banging again',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please correct the errors below.')
        self.assertContains(response, 'Capacity')


class EventUpdateViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        self.attendee = User.objects.create_user(
            email='tobi@gmail.com',
            password='56789',
            first_name='Tobi',
            last_name='User',
        )
        self.attendee.save()
        self.user.save()
        self.category = Category.objects.create(name='Technology', description='This is the future')
        self.event = Event.objects.create(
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

    def test_update_event_url_exists_at_desired_location(self):
        event = Event.objects.create(
            name='Google io',
            details='Android is coming for you',
            venue='Google Plex',
            date='2018-11-18',
            start_time='10:25:00',
            end_time='11:25:00',
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))

        # Check the user is logged in
        # self.assertEqual(str(response.context['user']), 'Iyanu User')

        # Check that we got a response 'success'
        
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/update_form.html')

    def test_event_form_is_on_update_event_page(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['form'])
        self.assertContains(response, 'name="category"')
        self.assertContains(response, 'name="capacity"')
        self.assertContains(response, 'name="name"')
        self.assertContains(response, 'maxlength="50"')
        self.assertContains(response, 'name="venue"')
        self.assertContains(response, f'maxlength="{EVENT_VENUE_MAX_LENGTH}"')
        self.assertContains(response, 'name="details"')
        self.assertContains(response, 'name="date"', html=False)
        self.assertContains(response, 'name="start_time"', html=False)
        self.assertContains(response, 'name="end_time"', html=False)

    def test_valid_update_event_form_on_can_update_event(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': 'Party Outside',
                'details': 'This party is gonna be banging again',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )
        new_response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(new_response.status_code, 200)
        self.assertEqual(Event.objects.last().details, 'This party is gonna be banging again')

    def test_update_event_accepts_title_at_character_limit(self):
        self.client.login(email=self.user.email, password='12345')
        title = 'T' * Event._meta.get_field('name').max_length
        response = self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': title,
                'details': 'Updated event details',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )

        self.assertRedirects(response, self.event.get_absolute_url())
        self.event.refresh_from_db()
        self.assertEqual(self.event.name, title)
        self.assertEqual(self.event.creator, self.user)

    def test_update_event_rejects_title_above_limit_with_clear_error(self):
        self.client.login(email=self.user.email, password='12345')
        title_limit = Event._meta.get_field('name').max_length
        response = self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': 'T' * (title_limit + 1),
                'details': 'Updated event details',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'Event title cannot exceed {title_limit} characters.',
        )
        self.event.refresh_from_db()
        self.assertEqual(self.event.name, 'Party Outside')
        self.assertEqual(self.event.creator, self.user)

    def test_update_rejects_end_time_not_after_start_time(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': 'Changed event',
                'details': 'Updated details',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '13:25:00',
                'end_time': '12:25:00',
                'category': self.category.pk,
                'capacity': 100,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('end_time', response.context['form'].errors)
        self.event.refresh_from_db()
        self.assertEqual(self.event.name, 'Party Outside')

    def test_non_creator_cannot_update_event(self):
        self.client.login(email=self.attendee.email, password='56789')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 403)

    def test_unauthenticated_user_redirected_to_login_on_update(self):
        """A logged-out user visiting the edit URL is redirected to login."""
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)  

    def test_creator_remains_unchanged_after_update(self):
        """After creator edits an event, creator field still points to original creator."""
        self.client.login(email=self.user.email, password='12345')
        original_creator = self.event.creator

        response = self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': 'Updated Event Name',
                'details': 'Updated details description',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
            }
        )

        # The edit must succeed before ownership is checked
        self.assertRedirects(response, self.event.get_absolute_url())
        self.event.refresh_from_db()
        self.assertEqual(self.event.name, 'Updated Event Name')
        self.assertEqual(self.event.creator, original_creator)

    def test_non_creator_cannot_post_update(self):
        """A non-creator's POST to the edit URL is refused and the event is unchanged."""
        self.client.login(email=self.attendee.email, password='56789')
        response = self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': 'Changed Name',
                'details': 'Changed details',
                'venue': 'Somewhere Else',
                'date': '2018-05-18',
                'start_time': '12:25:00',
                'end_time': '13:25:00',
                'category': self.category.pk,
            }
        )
        self.assertEqual(response.status_code, 403)
        self.event.refresh_from_db()
        self.assertEqual(self.event.name, 'Party Outside')
        self.assertEqual(self.event.details, 'This party is gonna be banging again')


class EventDeleteViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        self.attendee = User.objects.create_user(
            email='tobi@gmail.com',
            password='56789',
            first_name='Tobi',
            last_name='User',
        )
        self.attendee.save()
        self.user.save()
        self.category = Category.objects.create(name='Technology', description='This is the future')
        self.event = Event.objects.create(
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

    def test_delete_event_url_exists_at_desired_location(self):
        event = Event.objects.create(
            name='Google io',
            details='Android is coming for you',
            venue='Google Plex',
            date='2018-11-18',
            start_time='10:25:00',
            end_time='11:25:00',
            category=self.category,
            creator=self.user,
            capacity=100,
        )
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))

        # Check the user is logged in
        # self.assertEqual(str(response.context['user']), 'Iyanu User')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/delete.html')

    def test_delete_view_redirect_to_list_view(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        # self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse('events:event-list'))

    def test_non_creator_cannot_delete_event(self):
        self.client.login(email=self.attendee.email, password='56789')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 403)

    def test_unauthenticated_user_redirected_to_login_on_delete(self):
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_non_creator_cannot_post_delete(self):
        """A non-creator's POST to the delete URL is refused and the event still exists."""
        self.client.login(email=self.attendee.email, password='56789')
        response = self.client.post(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())


class AttendEventTestView(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        self.attendee = User.objects.create_user(
            email='tobi@gmail.com',
            password='56789',
            first_name='Tobi',
            last_name='User',
        )
        self.attendee.save()
        self.user.save()
        self.category = Category.objects.create(name='Technology', description='This is the future')
        self.event = Event.objects.create(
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

    def test_attend_event_url_exists_at_desired_location(self):
            event = Event.objects.create(
                name='Google io',
                details='Android is coming for you',
                venue='Google Plex',
                date='2018-11-18',
                start_time='10:25:00',
                end_time='11:25:00',
                category=self.category,
                creator=self.user,
                capacity=100,
            )
            self.client.login(email=self.user.email, password='12345')
            response = self.client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
            self.assertNotEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertNotEqual(response.status_code, 200)

    def test_attend_event_view_redirect_to_event_detail(self):
        self.client.login(email=self.user.email, password='12345')
        response = self.client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertRedirects(response, reverse('events:event-detail', kwargs={'pk': self.event.pk}))

    def test_attend_event_get_request_not_allowed(self):
        self.client.login(email='iyanu@gmail.com', password='12345')
        response = self.client.get(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertEqual(response.status_code, 405)
        self.assertNotIn(self.user, self.event.attendees.all())

    def test_not_attend_event_get_request_not_allowed(self):
        self.event.attendees.add(self.user)
        self.client.login(email='iyanu@gmail.com', password='12345')
        response = self.client.get(reverse('events:not_attend_event', kwargs={'event_id': self.event.id}))
        self.assertEqual(response.status_code, 405)
        self.assertIn(self.user, self.event.attendees.all())

    def test_not_attend_event_post_removes_attendee_and_redirects(self):
        self.event.attendees.add(self.user)
        self.client.login(email='iyanu@gmail.com', password='12345')
        response = self.client.post(reverse('events:not_attend_event', kwargs={'event_id': self.event.id}))
        self.assertRedirects(response, reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertNotIn(self.user, self.event.attendees.all())

    def test_attend_event_post_requires_csrf_token(self):
        from django.test import Client
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(email='iyanu@gmail.com', password='12345')
        response = csrf_client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertEqual(response.status_code, 403)
        self.assertNotIn(self.user, self.event.attendees.all())

    def test_not_attend_event_post_requires_csrf_token(self):
        from django.test import Client
        self.event.attendees.add(self.user)
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(email='iyanu@gmail.com', password='12345')
        response = csrf_client.post(reverse('events:not_attend_event', kwargs={'event_id': self.event.id}))
        self.assertEqual(response.status_code, 403)
        self.assertIn(self.user, self.event.attendees.all())

    def test_event_detail_renders_post_forms_with_csrf_token(self):
        self.client.login(email='iyanu@gmail.com', password='12345')

        attend_url = reverse('events:attend_event', kwargs={'event_id': self.event.id})
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        html = response.content.decode()
        self.assertEqual(response.status_code, 200)
        self.assertIn(f'action="{attend_url}"', html)
        self.assertContains(response, 'Join Event')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')

        self.event.attendees.add(self.user)
        not_attend_url = reverse('events:not_attend_event', kwargs={'event_id': self.event.id})
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        html = response.content.decode()
        self.assertEqual(response.status_code, 200)
        self.assertIn(f'action="{not_attend_url}"', html)
        self.assertContains(response, 'Cancel Attendance')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
