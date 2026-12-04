from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

# Create your tests here.

User = get_user_model()

class NotificationListAuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testvolunteer",
            password="TestPassword123!"
        )

    def test_logged_out_user_redirected_from_notifications(self):
        response = self.client.get("/notifications/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.url)

    def test_logged_in_user_can_view_notifications(self):
        self.client.login(username="testvolunteer", password="TestPassword123!")
        response = self.client.get("/notifications/")
        self.assertEqual(response.status_code, 200)