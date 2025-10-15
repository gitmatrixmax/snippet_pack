from analytics.models import Campaign, Metric
from django.db.models import Sum

def top_campaigns_by_spend(limit:int=10):
    return (Metric.objects
            .values("campaign__id","campaign__name")
            .annotate(spend_cents=Sum("spend_cents"))
            .order_by("-spend_cents")[:limit])
