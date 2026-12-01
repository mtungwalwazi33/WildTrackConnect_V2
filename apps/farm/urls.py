from django.urls import path
from . import views

app_name = "farm"

urlpatterns = [
    path("dashboard/", views.farm_dashboard, name="dashboard"),
    path("add/", views.farm_create, name="create"),

    # Farm properties
    path("<int:pk>/", views.farm_detail, name="detail"),
    path("<int:pk>/edit/", views.farm_update, name="update"),
    path(
        "<int:pk>/toggle-status/",
        views.farm_toggle_status,
        name="toggle_status",
    ),

    # Habitats
    path("habitats/", views.habitat_list, name="habitat_list"),
    path(
        "<int:farm_pk>/habitats/add/",
        views.habitat_create,
        name="habitat_create",
    ),
    path(
        "habitats/<int:pk>/",
        views.habitat_detail,
        name="habitat_detail",
    ),

    # Wildlife monitoring
    path("monitoring/", views.monitoring_overview, name="monitoring_overview"),
    path(
        "<int:farm_pk>/monitoring/",
        views.monitoring_list,
        name="monitoring_list",
    ),
    path(
        "<int:farm_pk>/monitoring/add/",
        views.monitoring_create,
        name="monitoring_create",
    ),
    path(
        "monitoring/<int:pk>/",
        views.monitoring_detail,
        name="monitoring_detail",
    ),
]