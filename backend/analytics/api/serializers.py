from rest_framework import serializers
from analytics.models import Campaign, Metric

class CampaignSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campaign
        fields = ["id","name","external_id","created_at"]

class MetricSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metric
        fields = ["id","campaign","date","impressions","clicks","spend_cents"]
