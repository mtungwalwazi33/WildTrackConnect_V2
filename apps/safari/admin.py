from django.contrib import admin
from .models import SafariExperience


@admin.register(SafariExperience)
class SafariExperienceAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'location',
        'price',
        'available',
    )

    list_filter = ('category', 'available', 'location')
    search_fields = ('name', 'location', 'description')
    list_editable = ('available',)