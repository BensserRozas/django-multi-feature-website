from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountAndLabTests(TestCase):
    def test_registration_creates_non_staff_user(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "new-user",
                "email": "demo@example.invalid",
                "password1": "A-safe-test-password-123",
                "password2": "A-safe-test-password-123",
            },
        )
        self.assertRedirects(response, reverse("accounts:login"))
        user = User.objects.get(username="new-user")
        self.assertFalse(user.is_staff)

    def test_cookie_counter_uses_safe_attributes(self):
        response = self.client.get(reverse("labs:cookie-session"))
        cookie = response.cookies["portfolio_page_count"]
        self.assertTrue(cookie["httponly"])
        self.assertEqual(cookie["samesite"], "Lax")

    def test_vote_is_post_only_and_session_scoped(self):
        url = reverse("labs:vote")
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.assertTrue(self.client.session["portfolio_voted"])
