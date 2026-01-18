from django.db import models

# Create your models here.
class RequestLog(models.Model):
    ip_address = models.GenericIPAddressField(
        db_index=True
    )

    timestamp = models.DateTimeField(
        auto_now_add=True,
        db_index=True
    )
    path = models.CharField(max_length=500, db_index=True)
     
class BlockedIP(models.Model):
    ip_address = models.CharField(max_length=45, unique=True)
    def __str__(self):
        return self.ip_address
