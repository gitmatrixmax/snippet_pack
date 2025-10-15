from django.db import models

class Campaign(models.Model):
    name = models.CharField(max_length=200)
    external_id = models.CharField(max_length=128, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Metric(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name="metrics")
    date = models.DateField()
    impressions = models.BigIntegerField(default=0)
    clicks = models.BigIntegerField(default=0)
    spend_cents = models.BigIntegerField(default=0)

    class Meta:
        unique_together = ("campaign","date")
