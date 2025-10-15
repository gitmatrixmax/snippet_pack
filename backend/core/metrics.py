from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter("api_requests_total","Total API requests", ["path","method","status"])
TASK_DURATION = Histogram("celery_task_seconds","Celery task duration seconds", ["task"])
