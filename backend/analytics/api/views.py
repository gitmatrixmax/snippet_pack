from rest_framework import viewsets, permissions, mixins
from rest_framework.response import Response
from rest_framework.decorators import action
from analytics.models import Campaign, Metric
from .serializers import CampaignSerializer, MetricSerializer
from analytics.selectors import top_campaigns_by_spend

class IsReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in ("GET","HEAD","OPTIONS"): return True
        return request.user and request.user.is_staff

class CampaignViewSet(viewsets.ModelViewSet):
    queryset = Campaign.objects.all().order_by("-id")
    serializer_class = CampaignSerializer
    permission_classes = [IsReadOnly]

    @action(detail=False, methods=["get"])
    def top_spend(self, request):
        data = list(top_campaigns_by_spend(limit=int(request.query_params.get("limit",10))))
        return Response(data)

class MetricViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Metric.objects.select_related("campaign").all().order_by("-date")
    serializer_class = MetricSerializer
    permission_classes = [IsReadOnly]
