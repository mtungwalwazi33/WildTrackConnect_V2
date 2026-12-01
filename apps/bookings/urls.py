
from django.urls import path
from . import views

app_name = "bookings"

urlpatterns = [
    # Customer booking pages
    path("", views.booking_list, name="booking_list"),
    path("create/", views.booking_create, name="booking_create"),
    path("<int:booking_id>/", views.booking_detail, name="booking_detail"),

    # Administrator booking management
    path("manage/", views.booking_admin_list, name="booking_admin"),
    path(
        "manage/<int:booking_id>/status/",
        views.booking_update_status,
        name="booking_update_status"
    ),
]
