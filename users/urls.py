from django.urls import path

from users.views import create_user, inicio, login

urlpatterns = [
    path('create', create_user),
    path('login',login),
    path('test', inicio)
]