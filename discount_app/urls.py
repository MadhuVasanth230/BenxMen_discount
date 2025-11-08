from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name = "discount_form"),
    path('benxmen/2025', views.users, name = "users")
]