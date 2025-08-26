from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("register/", views.register_flight, name="register_flight"),
    path("list/", views.list_flight, name="list_flight"),
    path("statistics/", views.statistics_flight, name="statistics_flight"),
]