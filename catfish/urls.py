from django.urls import path
from .views import add_catfish_record, catfish_record_list

urlpatterns = [
    path('add/', add_catfish_record, name='add_catfish'),
    path('list/', catfish_record_list, name='catfish_list'),
]