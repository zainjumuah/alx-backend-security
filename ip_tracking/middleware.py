from django.http import HttpResponse, HttpResponseForbidden # I almost forgot to import this last kid
from .models import RequestLog, BlockedIP # I'll define this model after this, chill
from django.utils.timezone import now
from django_ip_geolocation import Geolocation
from django.core.cache import cache

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request): #extract IP, (can do more but I'll get to this later)
        ip = request.META.get('REMOTE_ADDR')

        if BlockedIP.objects.filter(ip_address=ip).exists():
            return HttpResponseForbidden("Access denied(in the King of Zamunda's deeeeep voice): You are a thieeeeffffff. Shooooooo")
        geolocation = request.geolocation if hasattr(request, 'geolocation') else None
        country = None
        city = None
        if geolocation:
            cache_key = f"geo_{ip}"
            cached_geo = cache.get(cache_key)
            if cached_geo:
                country, city = cached_geo
            else:
                country = geolocation.country.get('name') if geolocation.country else None
                city = geolocation.city if hasattr(geolocation, 'city') else None
                cache.set(cache_key, (country, city), 86400)
        path = request.path
        timestamp = now()
        RequestLog.objects.create(
            ip_address=ip,
            timestamp=timestamp,
            path=path
        )

        response = self.get_response(request)
        return response
