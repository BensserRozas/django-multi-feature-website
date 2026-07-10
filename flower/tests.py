from io import BytesIO
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Category, Flower


class FlowerViewsTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.media_directory = tempfile.TemporaryDirectory()
        cls.media_override = override_settings(MEDIA_ROOT=cls.media_directory.name)
        cls.media_override.enable()

    @classmethod
    def tearDownClass(cls):
        cls.media_override.disable()
        cls.media_directory.cleanup()
        super().tearDownClass()

    def setUp(self):
        self.category = Category.objects.create(title="Demo")
        self.flower = Flower.objects.create(
            title="Existing flower", description="Synthetic", category=self.category
        )
        self.user = User.objects.create_user("flower-user", password="safe-test-password")

    def image_file(self):
        output = BytesIO()
        Image.new("RGB", (8, 8), "green").save(output, format="PNG")
        return SimpleUploadedFile("demo.png", output.getvalue(), content_type="image/png")

    def large_image_file(self):
        output = BytesIO()
        Image.new("RGB", (1200, 1200), "green").save(output, format="BMP")
        return SimpleUploadedFile("too-large.bmp", output.getvalue(), content_type="image/bmp")

    def test_anonymous_user_cannot_create(self):
        response = self.client.get(reverse("flowers:create"))
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={reverse('flowers:create')}")

    def test_authenticated_user_can_upload_image(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("flowers:create"),
            {
                "title": "Uploaded flower",
                "description": "Synthetic",
                "category": self.category.pk,
                "image": self.image_file(),
            },
        )
        created = Flower.objects.get(title="Uploaded flower")
        self.assertRedirects(response, created.get_absolute_url())
        self.assertTrue(created.image.name.startswith("flowers/demo"))
        self.assertTrue(created.image.name.endswith(".png"))

    def test_delete_requires_post(self):
        self.client.force_login(self.user)
        url = reverse("flowers:delete", args=[self.flower.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.assertFalse(Flower.objects.filter(pk=self.flower.pk).exists())

    def test_image_over_two_megabytes_is_rejected(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("flowers:create"),
            {
                "title": "Too large",
                "description": "Synthetic",
                "category": self.category.pk,
                "image": self.large_image_file(),
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "圖片大小不可超過 2 MB")
        self.assertFalse(Flower.objects.filter(title="Too large").exists())

    def test_unicode_slug_resolves(self):
        flower = Flower.objects.create(title="示範花卉", description="Synthetic", category=self.category)
        response = self.client.get(flower.get_absolute_url())
        self.assertEqual(response.status_code, 200)
