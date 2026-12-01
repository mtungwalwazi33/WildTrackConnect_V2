
from django.contrib import admin
from .models import Farm, Habitat, WildlifeMonitoring


@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "owner",
        "manager",
        "location",
        "area_hectares",
        "is_active",
    )
    list_filter = ("is_active", "province")
    search_fields = ("name", "location", "district", "province")
    ordering = ("name",)


@admin.register(Habitat)
class HabitatAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "farm",
        "habitat_type",
        "area_hectares",
        "condition",
    )
    list_filter = ("habitat_type", "condition")
    search_fields = ("name", "farm__name")


@admin.register(WildlifeMonitoring)
class WildlifeMonitoringAdmin(admin.ModelAdmin):
    list_display = (
        "farm",
        "species",
        "population_count",
        "monitoring_date",
        "observed_by",
    )
    list_filter = ("monitoring_date", "farm")
    search_fields = (
        "farm__name",
        "species__name",
        "observation_notes",
    )
    date_hierarchy = "monitoring_date"
