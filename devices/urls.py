from django.urls import path
from devices.views import create_device

urlpatterns = [
    path('create', create_device)
]