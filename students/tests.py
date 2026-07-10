from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentLabTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("student-user", password="safe-test-password")
        self.student = Student.objects.create(stdName="Demo", stdID="DEMO-001")

    def test_anonymous_write_redirects_to_login(self):
        response = self.client.get(reverse("students:create"))
        self.assertEqual(response.status_code, 302)

    def test_delete_requires_post(self):
        self.client.force_login(self.user)
        url = reverse("students:delete", args=[self.student.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
