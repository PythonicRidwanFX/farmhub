from django.urls import path
from .views import add_piggery_record, piggery_record_list

urlpatterns = [
    path('add/', add_piggery_record, name='add_piggery'),
    path('list/', piggery_record_list, name='piggery_list'),
]