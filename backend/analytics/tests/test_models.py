from django.test import TestCase
from analytics.models import Campaign, Metric

class CampaignModelTests(TestCase):
    def test_create_campaign(self):
        c = Campaign.objects.create(name="Test", external_id="ext-1")
        self.assertTrue(c.id)
