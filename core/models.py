from django.conf import settings
from django.db import models

class FarmType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    icon = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name


class FarmProfile(models.Model):
    EXPERIENCE_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('experienced', 'Experienced'),
    ]

    PURPOSE_CHOICES = [
        ('learn', 'Learn Farming'),
        ('start', 'Start a New Farm'),
        ('manage', 'Manage Existing Farm'),
        ('improve', 'Improve Productivity'),
        ('records', 'Keep Records'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='farm_profile'
    )
    farm_name = models.CharField(max_length=150)
    location = models.CharField(max_length=200, blank=True, null=True)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='beginner')
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES, default='start')
    farm_types = models.ManyToManyField(FarmType, related_name='profiles')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.farm_name


class FarmingGuide(models.Model):
    farm_type = models.ForeignKey(FarmType, on_delete=models.CASCADE, related_name='guides')
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title