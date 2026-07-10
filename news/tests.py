from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import NewsUnit


class NewsViewsTests(TestCase):
    def setUp(self):
        self.public_news = NewsUnit.objects.create(
            catego="公告",
            nickname="editor",
            title="Public demo",
            message="Synthetic content",
            enabled=True,
        )
        self.draft = NewsUnit.objects.create(
            catego="其他",
            nickname="editor",
            title="Draft demo",
            message="Synthetic draft",
            enabled=False,
        )
        self.staff = User.objects.create_user("staff", password="safe-test-password", is_staff=True)
        self.user = User.objects.create_user("viewer", password="safe-test-password")

    def test_public_list_hides_drafts(self):
        response = self.client.get(reverse("news:index"))
        self.assertContains(response, self.public_news.title)
        self.assertNotContains(response, self.draft.title)

    def test_detail_increments_view_count(self):
        self.client.get(reverse("news:detail", args=[self.public_news.pk]))
        self.public_news.refresh_from_db()
        self.assertEqual(self.public_news.press, 1)

    def test_non_staff_cannot_open_management(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("news:manage"))
        self.assertEqual(response.status_code, 302)

    def test_staff_can_create_news(self):
        self.client.force_login(self.staff)
        response = self.client.post(
            reverse("news:create"),
            {"catego": "更新", "title": "Created", "message": "Body", "enabled": "on"},
        )
        self.assertRedirects(response, reverse("news:manage"))
        self.assertTrue(NewsUnit.objects.filter(title="Created", nickname="staff").exists())

    def test_delete_requires_post(self):
        self.client.force_login(self.staff)
        url = reverse("news:delete", args=[self.public_news.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertTrue(NewsUnit.objects.filter(pk=self.public_news.pk).exists())
        self.client.post(url)
        self.assertFalse(NewsUnit.objects.filter(pk=self.public_news.pk).exists())
