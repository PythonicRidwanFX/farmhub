from django.contrib import admin
from .models import FarmType, FarmProfile, FarmingGuide

admin.site.register(FarmType)
admin.site.register(FarmProfile)
admin.site.register(FarmingGuide)