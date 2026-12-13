from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # login, logout and password pages come from Django (names: login, logout)
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("scheduling.urls")),
]
