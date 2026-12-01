
from django.db import models


class WildlifeSpecies(models.Model):
    CONSERVATION_STATUS = [
        ("LEAST_CONCERN", "Least Concern"),
        ("NEAR_THREATENED", "Near Threatened"),
        ("VULNERABLE", "Vulnerable"),
        ("ENDANGERED", "Endangered"),
        ("CRITICALLY_ENDANGERED", "Critically Endangered"),
    ]

    name = models.CharField(max_length=150)
    scientific_name = models.CharField(max_length=150, blank=True)
    category = models.CharField(max_length=100)
    description = models.TextField()
    conservation_status = models.CharField(
        max_length=30,
        choices=CONSERVATION_STATUS,
        default="LEAST_CONCERN"
    )
    estimated_population = models.PositiveIntegerField(default=0)
    image = models.ImageField(
        upload_to="conservation/species/",
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]


class WildlifeSighting(models.Model):
    species = models.ForeignKey(
        WildlifeSpecies,
        on_delete=models.CASCADE,
        related_name="sightings"
    )
    location = models.CharField(max_length=200)
    sighting_date = models.DateField()
    number_observed = models.PositiveIntegerField(default=1)
    observations = models.TextField(blank=True)
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.species.name} - {self.location}"

    class Meta:
        ordering = ["-sighting_date"]


class ConservationProject(models.Model):
    STATUS_CHOICES = [
        ("PLANNED", "Planned"),
        ("ONGOING", "Ongoing"),
        ("COMPLETED", "Completed"),
        ("ON_HOLD", "On Hold"),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PLANNED"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]


class WildlifePopulationSurvey(models.Model):
    SURVEY_METHODS = [
        ("AERIAL", "Aerial Survey"),
        ("GROUND", "Ground Survey"),
        ("CAMERA", "Camera Trap"),
        ("TRACKING", "GPS Tracking"),
        ("OTHER", "Other"),
    ]

    species = models.ForeignKey(
        WildlifeSpecies,
        on_delete=models.CASCADE,
        related_name="population_surveys"
    )

    survey_date = models.DateField()

    location = models.CharField(max_length=200)

    estimated_population = models.PositiveIntegerField()

    survey_method = models.CharField(
        max_length=20,
        choices=SURVEY_METHODS,
        default="GROUND"
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.species.name} - {self.survey_date}"

    class Meta:
        ordering = ["-survey_date"]
        verbose_name = "Wildlife Population Survey"
        verbose_name_plural = "Wildlife Population Surveys"
