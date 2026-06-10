from django.db import models
from core.models import FarmProfile

class PoultryRecord(models.Model):
    profile = models.ForeignKey(FarmProfile, on_delete=models.CASCADE, related_name='poultry_records')
    batch_name = models.CharField(max_length=100)
    bird_count = models.PositiveIntegerField(default=0)
    feed_used = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    mortality = models.PositiveIntegerField(default=0)
    egg_production = models.PositiveIntegerField(default=0)
    vaccination = models.CharField(max_length=100, blank=True, null=True)
    date = models.DateField()

    def __str__(self):
        return f"{self.batch_name} - {self.date}"