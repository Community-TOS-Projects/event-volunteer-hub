from django.test import TestCase
from django.urls import reverse
from meethub.accounts.models import Account
from meethub.actions.models import Action


class NotificationLoginFlowTests(TestCase):
    def setUp(self):
        self.email = "volunteer@example.com"
        self.password = "StrongPass123!"
        self.user = Account.objects.create_user(
            email=self.email,
            password=self.password,
        )

    def test_unauthenticated_redirect_and_post_login_return(self):
        notifications_url = reverse("actions:notification_list")
        response = self.client.get(notifications_url)
        self.assertEqual(response.status_code, 302)
        self.assertIn(f"next={notifications_url}", response["Location"])

        login_url = response["Location"]
        login_response = self.client.post(
            login_url,
            {"username": self.email, "password": self.password},
            follow=True,
        )
        self.assertEqual(login_response.status_code, 200)
        self.assertEqual(login_response.request["PATH_INFO"], notifications_url)

    def test_authenticated_user_sees_notifications(self):
    
        other_user = Account.objects.create_user(
            email="coordinator@example.com",
            first_name="Event",
            last_name="Coordinator",
            password="StrongPass123!",
        )
        Action.objects.create(
            user=other_user,
            
        )

        self.client.login(email=self.email, password=self.password)
        response = self.client.get(reverse("actions:notification_list"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("actions", response.context)
