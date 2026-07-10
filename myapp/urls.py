from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("labs/basics/", views.basics, name="basics-lab"),
]
