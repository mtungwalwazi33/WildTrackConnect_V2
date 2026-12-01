
from django.contrib import admin
from .models import (
    WildlifeSpecies,
    WildlifeSighting,
    ConservationProject,
)


@admin.register(WildlifeSpecies)
class WildlifeSpeciesAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "scientific_name",
        "category",
        "conservation_status",
        "estimated_population",
    )
    list_filter = ("category", "conservation_status")
    search_fields = ("name", "scientific_name")


@admin.register(WildlifeSighting)
class WildlifeSightingAdmin(admin.ModelAdmin):
    list_display = (
        "species",
        "location",
        "sighting_date",
        "number_observed",
    )
    list_filter = ("sighting_date",)
    search_fields = ("species__name", "location")


@admin.register(ConservationProject)
class ConservationProjectAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "location",
        "start_date",
        "status",
    )
    list_filter = ("status",)
    search_fields = ("name", "location")
