
from django.conf import settings
from django.db import models


class Farm(models.Model):
    name = models.CharField(max_length=200)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="owned_farms",
        limit_choices_to={"role": "FARM_OWNER"},
    )
    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="managed_farms",
        limit_choices_to={"role": "FARM_MANAGER"},
    )
    location = models.CharField(max_length=200)
    district = models.CharField(max_length=100, blank=True)
    province = models.CharField(max_length=100, blank=True)
    area_hectares = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    description = models.TextField(blank=True)
    established_date = models.DateField(null=True, blank=True)
    image = models.ImageField(
        upload_to="farms/",
        blank=True,
        null=True,
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Farm Property"
        verbose_name_plural = "Farm Properties"

    def __str__(self):
        return self.name


class Habitat(models.Model):
    class HabitatType(models.TextChoices):
        GRASSLAND = "GRASSLAND", "Grassland"
        WOODLAND = "WOODLAND", "Woodland"
        WETLAND = "WETLAND", "Wetland"
        FOREST = "FOREST", "Forest"
        SAVANNA = "SAVANNA", "Savanna"
        RIVERINE = "RIVERINE", "Riverine"
        OTHER = "OTHER", "Other"

    farm = models.ForeignKey(
        Farm,
        on_delete=models.CASCADE,
        related_name="habitats",
    )
    name = models.CharField(max_length=150)
    habitat_type = models.CharField(
        max_length=20,
        choices=HabitatType.choices,
    )
    area_hectares = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    description = models.TextField(blank=True)
    condition = models.CharField(
        max_length=100,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["farm", "name"]

    def __str__(self):
        return f"{self.name} - {self.farm.name}"


class WildlifeMonitoring(models.Model):
    farm = models.ForeignKey(
        Farm,
        on_delete=models.CASCADE,
        related_name="monitoring_records",
    )
    habitat = models.ForeignKey(
        Habitat,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="monitoring_records",
    )
    species = models.ForeignKey(
        "conservation.WildlifeSpecies",
        on_delete=models.PROTECT,
        related_name="farm_monitoring_records",
    )
    population_count = models.PositiveIntegerField()
    monitoring_date = models.DateField()
    observed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="wildlife_monitoring_records",
    )
    observation_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-monitoring_date"]
        verbose_name = "Wildlife Monitoring Record"
        verbose_name_plural = "Wildlife Monitoring Records"

    def __str__(self):
        return (
            f"{self.species} - {self.farm.name} "
            f"({self.monitoring_date})"
        )
