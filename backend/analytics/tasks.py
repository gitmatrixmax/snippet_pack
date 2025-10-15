import time
from core.celery import app
from core.metrics import TASK_DURATION
from analytics.models import Campaign
from analytics.services import record_metric

@app.task(name="analytics.sync_campaign_metrics")
def sync_campaign_metrics(campaign_id:int):
    with TASK_DURATION.labels(task="sync_campaign_metrics").time():
        # Example: call external API (anonymized here)
        time.sleep(0.1)
        campaign = Campaign.objects.get(id=campaign_id)
        # Simulated values
        record_metric(campaign=campaign, impressions=1000, clicks=47, spend_cents=12345)
        return {"status":"ok","campaign_id":campaign_id}
