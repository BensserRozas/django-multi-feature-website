from django.urls import path

from . import views


app_name = "labs"

urlpatterns = [
    path("cookie-session/", views.page_count, name="cookie-session"),
    path("cookie-session/vote/", views.vote, name="vote"),
]
