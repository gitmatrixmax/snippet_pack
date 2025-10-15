from rest_framework.routers import DefaultRouter
from .views import CampaignViewSet, MetricViewSet

router = DefaultRouter()
router.register(r"campaigns", CampaignViewSet, basename="campaign")
router.register(r"metrics", MetricViewSet, basename="metric")
urlpatterns = router.urls
