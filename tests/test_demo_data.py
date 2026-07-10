from django.core.management import call_command
from django.test import TestCase

from boardapp.models import BoardUnit
from flower.models import Flower
from news.models import NewsUnit


class DemoDataTests(TestCase):
    def test_fixture_loads_without_private_account_data(self):
        call_command("loaddata", "fixtures/demo_data.json", verbosity=0)
        self.assertEqual(Flower.objects.count(), 3)
        self.assertEqual(NewsUnit.objects.count(), 4)
        self.assertEqual(BoardUnit.objects.count(), 2)
