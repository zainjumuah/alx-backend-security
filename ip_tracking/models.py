from django.db import models

# Create your models here.
class RequestLog(models.Model):
    ip_address = models.GenericIPAddressField(db_index=True)
    timestamp = models.DateTimeField(auto_now_add=True,db_index=True)
    path = models.CharField(max_length=500, db_index=True)
    country = models.CharField(max_length=100, blank=True, null=True) #for example: naija
    city = models.CharField(max_length=100, blank=True, null=True) # eg Akure, Lago, IB

    def __str__(self):
        return f"{self.ip_address} - {self.path} at {self.timestamp}"
    
class BlockedIP(models.Model):
    ip_address = models.CharField(max_length=45, unique=True)
    def __str__(self):
        return self.ip_address
    
class SuspiciousIP(models.Model):
    ip_address = models.CharField(max_length=45, unique=True)
    reason = models.TextField()
    flagged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ip_address} - {self.reason}"

