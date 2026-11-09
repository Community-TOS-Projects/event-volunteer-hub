from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
User = get_user_model()

from meethub.comments.models import Comment
from meethub.comments.forms import CommentForm

from meethub.events.models import Event, Category

User = get_user_model()


class EventListViewTest(TestCase):

    def setUp(self):
        user = User.objects.create_user(
            email='iyanu@gmail.com',
            password='12345',
            first_name='Iyanu',
            last_name='User',
        )
        user.save()

        category = Category.objects.create(name='Technology', description='This is the future')

        number_of_events = 15
        for event_num in range(number_of_events):
            Event.objects.create(
                name='Party Outside',
                details='This party is gonna be banging again',
                venue='Mapo Hall',
                date='2018-05-18',
                start_time='12:25:00',
                end_time='13:25:00',
                category=category,
                creator=user,
            )

    def test_view_url_exists_at_desired_location(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        resp = self.client.get('')

        # Check the user is logged in
        self.assertEqual(str(resp.context['user']), 'User Iyanu')

        # Check that we got a response 'success'
        self.assertEqual(resp.status_code, 200)

    def test_view_url_accessible_by_name(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        resp = self.client.get(reverse('events:event-list'))
        self.assertEqual(resp.status_code, 200)

    def test_view_uses_correct_template(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        resp = self.client.get(reverse('events:event-list'))
        self.assertEqual(resp.status_code, 200)
        self.assertTemplateUsed(resp, 'events/list_of_events.html')

    def test_pagination_is_ten(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        resp = self.client.get(reverse('events:event-list'))
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('is_paginated' in resp.context)
        self.assertTrue(resp.context['is_paginated'] == True)
        self.assertTrue(len(resp.context['events']) == 10)

    def test_list_all_events_on_second_page(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        resp = self.client.get(reverse('events:event-list') + '?page=2')
        self.assertEqual(resp.status_code, 200)
        self.assertTrue('is_paginated' in resp.context)
        self.assertTrue(resp.context['is_paginated'] == True)
        self.assertTrue(len(resp.context['events']) == 5)


class EventDetailViewTest(TestCase):

    def setUp(self):
<<<<<<< HEAD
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
=======
        self.user = User.objects.create_user(email = 'iyanu@gmail.com', password = '12345')
        self.attendee = User.objects.create_user(username='tobi', password=56789)
>>>>>>> pr-38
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
        )

    def test_detail_of_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(self.event.get_absolute_url())

        # Check the user is logged in
        self.assertEqual(str(response.context['user']), 'User Iyanu')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/detail.html')

    def test_name_of_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(self.event.get_absolute_url())
        self.assertContains(response, self.event.name, html=True)

    def test_details_of_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(self.event.get_absolute_url())
        self.assertContains(response, self.event.details, html=True)

    def test_category_of_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(self.category, self.event.category)

    def test_creator_of_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(self.event.get_absolute_url())
        self.assertContains(response, self.event.creator.get_fullname())

    def test_list_attendees_for_a_detail_event(self):
<<<<<<< HEAD
        self.event.attendees.add(self.attendee)
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['attending'])
        self.assertContains(response, self.attendee.get_fullname())
 
    def test_list_of_comments_for_a_detail_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['comments']), self.event.comments.all().count())

    def test_comment_form_on_event_detail_page(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-detail', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['form'])

    def test_create_comment_form_displays_comment_on_event_detail_page(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        comment = Comment.objects.create(comment='Wow, how far', created_by=self.user, event=self.event)
        response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Wow')

    def test_valid_create_comment_form_on_event_detail_page_can_post_comment(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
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
        )

    def test_create_event_url_exists_at_desired_location(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get('/events/new/')

        # Check the user is logged in
        self.assertEqual(str(response.context['user']), 'User Iyanu')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-create'))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/create_form.html')

    def test_event_form_is_on_create_event_page(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-create'))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['form'])

    def test_create_event_form_displays_event_on_event_detail_page(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
        event = Event.objects.create(
            name='Party Outside',
            details='This party is gonna be banging again',
            venue='Mapo Hall',
            date='2018-05-18',
            start_time='12:25:00',
            end_time='13:25:00',
            category=self.category,
            creator=self.user,
        )
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
        event = Event.objects.create(name='Party Outside', details='This party is gonna be banging again',
                                     venue='Mapo Hall',
                                     date='2018-05-18', time='12:25:00', category=self.category, creator=self.user)
>>>>>>> pr-38
        response = self.client.get(event.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'party is gonna')

    def test_valid_create_event_form_on_can_post_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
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
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
        response = self.client.post(reverse('events:event-create'),
                                    data={'name': 'Party Outside', 'details': 'This party is gonna be banging again',
                                          'venue': 'Mapo Hall', 'date': '2018-05-18', 'time': '12:25:00',
                                          'category': self.category, 'creator': self.user})
>>>>>>> pr-38
        new_response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(new_response.status_code, 200)
        self.assertEqual(Event.objects.last().details, 'This party is gonna be banging again')


class EventUpdateViewTest(TestCase):

    def setUp(self):
<<<<<<< HEAD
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
=======
        self.user = User.objects.create_user(email='iyanu@gmail.com', password='12345')
>>>>>>> pr-38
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
        )

    def test_update_event_url_exists_at_desired_location(self):
<<<<<<< HEAD
        event = Event.objects.create(
            name='Google io',
            details='Android is coming for you',
            venue='Google Plex',
            date='2018-11-18',
            start_time='10:25:00',
            end_time='11:25:00',
            category=self.category,
            creator=self.user,
        )
        self.client.login(username='iyanu@gmail.com', password='12345')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))

        # Check the user is logged in
        # self.assertEqual(str(response.context['user']), 'Iyanu User')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        event = Event.objects.create(name='Google io', details='Android is coming for you',
                                          venue='Google Plex',
                                          date='2018-11-18', time='10:25:00', category=self.category, creator=self.user)
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))

        # Check the user is logged in
        
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/update_form.html')

    def test_event_form_is_on_update_event_page(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.context['form'])

    def test_valid_update_event_form_on_can_update_event(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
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
            },
        )
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
        response = self.client.post(reverse('events:event-update', kwargs={'pk': self.event.pk}),
                                    data={'name': 'Party Outside', 'details': 'This party is gonna be banging again',
                                          'venue': 'Mapo Hall', 'date': '2018-05-18', 'time': '12:25:00',
                                          'category': self.category, 'creator': self.user})
>>>>>>> pr-38
        new_response = self.client.get(self.event.get_absolute_url())
        self.assertEqual(new_response.status_code, 200)
        self.assertEqual(Event.objects.last().details, 'This party is gonna be banging again')

    def test_non_creator_cannot_update_event(self):
        other_user = User.objects.create_user(email='tobi@gmail.com', password='56789')
        self.client.login(email='tobi@gmail.com', password='56789')
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 403)

    def test_unauthenticated_user_redirected_to_login_on_update(self):
        """A logged-out user visiting the edit URL is redirected to login."""
        response = self.client.get(reverse('events:event-update', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)  

    def test_creator_remains_unchanged_after_update(self):
        """After creator edits an event, creator field still points to original creator."""
        self.client.login(email='iyanu@gmail.com', password='12345')
        original_creator = self.event.creator

        self.client.post(
            reverse('events:event-update', kwargs={'pk': self.event.pk}),
            data={
                'name': 'Updated Event Name',
                'details': 'Updated details description',
                'venue': 'Mapo Hall',
                'date': '2018-05-18',
                'time': '12:25:00',
                'category': self.category.pk,
            }
        )

        self.event.refresh_form_db()
        self.assertEqual(self.event.creator, original_creator)


class EventDeleteViewTest(TestCase):

    def setUp(self):
<<<<<<< HEAD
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
=======
        self.user = User.objects.create_user(email='iyanu@gmail.com', password='12345')
>>>>>>> pr-38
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
        )

    def test_delete_event_url_exists_at_desired_location(self):
<<<<<<< HEAD
        event = Event.objects.create(
            name='Google io',
            details='Android is coming for you',
            venue='Google Plex',
            date='2018-11-18',
            start_time='10:25:00',
            end_time='11:25:00',
            category=self.category,
            creator=self.user,
        )
        self.client.login(username='iyanu@gmail.com', password='12345')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))

        # Check the user is logged in
        # self.assertEqual(str(response.context['user']), 'Iyanu User')

        # Check that we got a response 'success'
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        event = Event.objects.create(name='Google io', details='Android is coming for you',
                                          venue='Google Plex',
                                          date='2018-11-18', time='10:25:00', category=self.category, creator=self.user)
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))

        
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/delete.html')

    def test_delete_view_redirect_to_list_view(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.post(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        # self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse('events:event-list'))

    def test_non_creator_cannot_delete_event(self):
        other_user = User.objects.create_user(email='tobi@gmail.com', password='56789')
        self.client.login(email='tobi@gmail.com', password='56789')
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 403)

    def test_unauthenticated_user_redirected_to_login_on_delete(self):
        response = self.client.get(reverse('events:event-delete', kwargs={'pk': self.event.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)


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
        )

    def test_attend_event_url_exists_at_desired_location(self):
<<<<<<< HEAD
        event = Event.objects.create(
            name='Google io',
            details='Android is coming for you',
            venue='Google Plex',
            date='2018-11-18',
            start_time='10:25:00',
            end_time='11:25:00',
            category=self.category,
            creator=self.user,
        )
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        event = Event.objects.create(name='Google io', details='Android is coming for you',
                                          venue='Google Plex',
                                          date='2018-11-18', time='10:25:00', category=self.category, creator=self.user)
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertNotEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertNotEqual(response.status_code, 200)

    def test_attend_event_view_redirect_to_event_detail(self):
<<<<<<< HEAD
        self.client.login(username='iyanu@gmail.com', password='12345')
=======
        self.client.login(email = 'iyanu@gmail.com', password = '12345')
>>>>>>> pr-38
        response = self.client.post(reverse('events:attend_event', kwargs={'event_id': self.event.id}))
        self.assertRedirects(response, reverse('events:event-detail', kwargs={'pk': self.event.pk}))






