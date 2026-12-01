
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrator"
        TOURIST = "TOURIST", "Tourist"
        FARM_OWNER = "FARM_OWNER", "Farm Owner"
        FARM_MANAGER = "FARM_MANAGER", "Farm Manager"
        SAFARI_OPERATOR = "SAFARI_OPERATOR", "Safari Operator"
        SAFARI_GUIDE = "SAFARI_GUIDE", "Safari Guide"
        CONSERVATION_OFFICER = "CONSERVATION_OFFICER", "Conservation Officer"
        WILDLIFE_RESEARCHER = "WILDLIFE_RESEARCHER", "Wildlife Researcher"

    role = models.CharField(
        max_length=30,
        choices=Role.choices,
        default=Role.TOURIST,
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True,
    )

    email = models.EmailField(
        unique=True,
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
