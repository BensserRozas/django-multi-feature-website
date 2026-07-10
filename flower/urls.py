from django.urls import path

from . import views


app_name = "flowers"

urlpatterns = [
    path("", views.flower_list, name="list"),
    path("new/", views.create, name="create"),
    path("<int:pk>/edit/", views.edit, name="edit"),
    path("<int:pk>/delete/", views.delete, name="delete"),
    path("<str:slug>/", views.detail, name="detail"),
]
