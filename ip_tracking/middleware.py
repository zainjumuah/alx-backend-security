from django.http import HttpResponse
from .models import RequestLog # I'll define this model after this, chill
from django.utils.timezone import now

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request): #extract IP, (can do more but I'll get to this later)
        ip = request.META.get('REMOTE_ADDR')
        path = request.path
        timestamp = now()

        RequestLog.objects.create(
            ip_address=ip,
            timestamp=timestamp,
            path=path
        )

        response = self.get_response(request)
        return response