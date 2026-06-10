from django.db import models
from core.models import FarmProfile

class PiggeryRecord(models.Model):
    profile = models.ForeignKey(FarmProfile, on_delete=models.CASCADE, related_name='piggery_records')
    pen_name = models.CharField(max_length=100)
    pig_count = models.PositiveIntegerField(default=0)
    feed_used = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    breeding_status = models.CharField(max_length=100, blank=True, null=True)
    health_status = models.CharField(max_length=100, blank=True, null=True)
    average_weight = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    date = models.DateField()

    def __str__(self):
        return f"{self.pen_name} - {self.date}"