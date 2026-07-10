from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("myapp.urls")),
    path("accounts/", include("CookieSessionApp.urls")),
    path("news/", include("news.urls")),
    path("board/", include("boardapp.urls")),
    path("flowers/", include("flower.urls")),
    path("labs/students/", include("students.urls")),
    path("labs/", include("CookieSessionApp.lab_urls")),
    path("captcha/", include("captcha.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
