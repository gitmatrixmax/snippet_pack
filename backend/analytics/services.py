from analytics.models import Campaign, Metric
from django.utils import timezone
from datetime import date

def record_metric(*, campaign: Campaign, impressions:int, clicks:int, spend_cents:int, day:date|None=None)->Metric:
    day = day or timezone.now().date()
    metric, _ = Metric.objects.update_or_create(
        campaign=campaign, date=day,
        defaults={"impressions":impressions,"clicks":clicks,"spend_cents":spend_cents},
    )
    return metric
