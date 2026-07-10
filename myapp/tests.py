from django.test import TestCase
from django.urls import reverse


class SmokeTests(TestCase):
    def test_public_pages_render(self):
        for route in ("home", "news:index", "board:list", "flowers:list", "labs:cookie-session"):
            with self.subTest(route=route):
                self.assertEqual(self.client.get(reverse(route)).status_code, 200)

    def test_missing_objects_return_404(self):
        self.assertEqual(self.client.get(reverse("news:detail", args=[999999])).status_code, 404)
        self.assertEqual(self.client.get(reverse("flowers:detail", args=["missing"])).status_code, 404)
