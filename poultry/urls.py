from django.urls import path
from .views import add_poultry_record, poultry_record_list

urlpatterns = [
    path('add/', add_poultry_record, name='add_poultry'),
    path('list/', poultry_record_list, name='poultry_list'),
]
