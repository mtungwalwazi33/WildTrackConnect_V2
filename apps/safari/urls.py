
from django.urls import path
from . import views

app_name = "safari"

urlpatterns = [
    # Public Safari pages
    path("", views.safari_list, name="safari_list"),

    path(
        "category/<slug:category_slug>/",
        views.safari_category,
        name="safari_category"
    ),

    path(
        "package/<slug:package_slug>/",
        views.safari_package_detail,
        name="safari_package_detail"
    ),

    path(
        "<int:experience_id>/",
        views.safari_detail,
        name="safari_detail"
    ),

    # Safari Package Management
    path(
        "manage/packages/",
        views.package_management,
        name="package_management"
    ),

    path(
        "manage/packages/create/",
        views.package_create,
        name="package_create"
    ),

    path(
        "manage/packages/<int:package_id>/edit/",
        views.package_edit,
        name="package_edit"
    ),

    path(
        "manage/packages/<int:package_id>/delete/",
        views.package_delete,
        name="package_delete"
    ),
]
