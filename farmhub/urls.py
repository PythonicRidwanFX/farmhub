from django.contrib import admin
from django.urls import path, include
from core.views import home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('catfish/', include('catfish.urls')),
    path('poultry/', include('poultry.urls')),
    path('piggery/', include('piggery.urls')),
]