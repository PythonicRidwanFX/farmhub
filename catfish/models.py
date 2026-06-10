from django.db import models
from core.models import FarmProfile

class CatfishRecord(models.Model):
    profile = models.ForeignKey(FarmProfile, on_delete=models.CASCADE, related_name='catfish_records')
    pond_name = models.CharField(max_length=100)
    fish_count = models.PositiveIntegerField(default=0)
    feed_used = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    water_status = models.CharField(max_length=100)
    mortality = models.PositiveIntegerField(default=0)
    average_weight = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    harvest_ready = models.BooleanField(default=False)
    date = models.DateField()

    def __str__(self):
        return f"{self.pond_name} - {self.date}"