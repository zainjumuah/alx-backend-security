from celery import shared_task
from django.utils.timezone import now, timedelta
from django.db.modles import Count
from .models import RequestLog, SuspiciousIP

@shared_task
def detect_anomalies():
    one_hour_ago = now() - timedelta(hours=1)

    recent_logs = RequestLog.objects.filter(timestamp__gte=one_hour_ago)  
    high_volume_ips = recent_logs.values('ip_address').annotate(request_count=Count('id')).filter(request_count__gt=100)
    sensitive_paths = ['/admin', '/login']  # Add more as needed sha
    sensitive_access_ips = recent_logs.filter(path__in=sensitive_paths).values('ip_address').distinct()
    suspicious_ips = set()
    for entry in high_volume_ips:
        suspicious_ips.add((entry['ip_address'], f"Exceeded 100 requests/hour: {entry['request_count']} requests"))
    
    for entry in sensitive_access_ips:
        ip = entry['ip_address']
        # Count accesses to sensitive paths for reason
        access_count = recent_logs.filter(ip_address=ip, path__in=sensitive_paths).count()
        suspicious_ips.add((ip, f"Accessed sensitive paths {access_count} times (e.g., /admin, /login)"))
    
    for ip, reason in suspicious_ips:
        if not SuspiciousIP.objects.filter(ip_address=ip).exists():
            SuspiciousIP.objects.create(ip_address=ip, reason=reason)
    
    return f"Flagged {len(suspicious_ips)} suspicious IPs"