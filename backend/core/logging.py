import logging, uuid
from django.utils.deprecation import MiddlewareMixin

log = logging.getLogger(__name__)

class RequestIDMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        return None

def get_request_id(request):
    return getattr(request, "request_id", "unknown")
