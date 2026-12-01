
from django.db import models
from django.utils.text import slugify


class SafariExperience(models.Model):

    CATEGORY_CHOICES = [
        ('GAME_DRIVE', 'Game Drives'),
        ('HUNTING', 'Hunting Experiences'),
        ('PHOTOGRAPHY', 'Wildlife Photography'),
        ('WALKING_SAFARI', 'Walking Safaris'),
        ('BIRD_WATCHING', 'Bird Watching'),
        ('CULTURAL', 'Cultural Experiences'),
        ('BOAT_SAFARI', 'Boat Safaris'),
    ]

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()
    location = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    available = models.BooleanField(default=True)

    image = models.ImageField(
        upload_to='safari/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = 'Safari Experience'
        verbose_name_plural = 'Safari Experiences'


class SafariPackage(models.Model):

    category = models.CharField(
        max_length=30,
        choices=SafariExperience.CATEGORY_CHOICES
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    description = models.TextField()

    location = models.CharField(
        max_length=200,
        default='Hwange, Zimbabwe'
    )

    duration = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    available = models.BooleanField(default=True)

    image = models.ImageField(
        upload_to='safari/packages/',
        blank=True,
        null=True
    )

    highlights = models.TextField(blank=True)

    important_information = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            candidate = base_slug
            counter = 1

            while SafariPackage.objects.filter(
                slug=candidate
            ).exclude(pk=self.pk).exists():
                candidate = f'{base_slug}-{counter}'
                counter += 1

            self.slug = candidate

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = 'Safari Package'
        verbose_name_plural = 'Safari Packages'
