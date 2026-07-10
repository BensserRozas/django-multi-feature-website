from captcha.models import CaptchaStore
from django.test import TestCase
from django.urls import reverse

from .models import BoardUnit


class BoardViewsTests(TestCase):
    def test_valid_captcha_creates_post(self):
        key = CaptchaStore.generate_key()
        answer = CaptchaStore.objects.get(hashkey=key).response
        response = self.client.post(
            reverse("board:create"),
            {
                "btitle": "Demo title",
                "bname": "Demo visitor",
                "bgender": "O",
                "bemail": "",
                "bcontent": "Synthetic message",
                "captcha_0": key,
                "captcha_1": answer,
            },
        )
        self.assertRedirects(response, reverse("board:list"))
        self.assertEqual(BoardUnit.objects.count(), 1)

    def test_invalid_captcha_does_not_create_post(self):
        key = CaptchaStore.generate_key()
        response = self.client.post(
            reverse("board:create"),
            {
                "btitle": "Demo title",
                "bname": "Demo visitor",
                "bgender": "O",
                "bcontent": "Synthetic message",
                "captcha_0": key,
                "captcha_1": "WRONG",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(BoardUnit.objects.count(), 0)
