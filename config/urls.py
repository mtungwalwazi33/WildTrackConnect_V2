
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("", lambda request: redirect("safari:safari_list"), name="home"),
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("dashboard/", include("apps.dashboard.urls")),
    path("safari/", include("apps.safari.urls")),
    path("bookings/", include("apps.bookings.urls")),
    path("conservation/", include("apps.conservation.urls")),
    path("farm/", include("apps.farm.urls")),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
