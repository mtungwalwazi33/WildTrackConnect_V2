
from django.urls import path
from . import views

app_name = "conservation"

urlpatterns = [
    path("", views.conservation_dashboard, name="dashboard"),

    # Wildlife species
    path("species/", views.species_list, name="species_list"),
    path("species/add/", views.species_create, name="species_create"),
    path("species/<int:pk>/edit/", views.species_update, name="species_update"),
    path("species/<int:pk>/delete/", views.species_delete, name="species_delete"),

    # Wildlife sightings
    path("sightings/", views.sighting_list, name="sighting_list"),
    path("sightings/add/", views.sighting_create, name="sighting_create"),
    path("sightings/<int:pk>/edit/", views.sighting_update, name="sighting_update"),
    path("sightings/<int:pk>/delete/", views.sighting_delete, name="sighting_delete"),

    # Conservation projects
    path("projects/", views.project_list, name="project_list"),
    path("projects/add/", views.project_create, name="project_create"),
    path("projects/<int:pk>/edit/", views.project_update, name="project_update"),
    path("projects/<int:pk>/delete/", views.project_delete, name="project_delete"),

    # Wildlife population surveys
    path("population-surveys/", views.population_survey_list, name="population_survey_list"),
    path("population-surveys/add/", views.population_survey_create, name="population_survey_create"),
    path("population-surveys/<int:pk>/edit/", views.population_survey_update, name="population_survey_update"),
    path("population-surveys/<int:pk>/delete/", views.population_survey_delete, name="population_survey_delete"),
]
