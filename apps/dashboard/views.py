
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.safari.models import SafariExperience
from apps.bookings.models import Booking
from apps.conservation.models import (
    WildlifeSpecies,
    WildlifeSighting,
    ConservationProject,
    WildlifePopulationSurvey,
)
from apps.farm.models import Farm, WildlifeMonitoring


@login_required
def dashboard_view(request):
    context = {
        # Safari statistics
        "safari_count": SafariExperience.objects.count(),
        "available_safari_count": SafariExperience.objects.filter(
            available=True
        ).count(),

        # Booking statistics
        "booking_count": Booking.objects.count(),
        "pending_booking_count": Booking.objects.filter(
            status="PENDING"
        ).count(),
        "confirmed_booking_count": Booking.objects.filter(
            status="CONFIRMED"
        ).count(),
        "completed_booking_count": Booking.objects.filter(
            status="COMPLETED"
        ).count(),

        # Conservation statistics
        "wildlife_species_count": WildlifeSpecies.objects.count(),
        "wildlife_sighting_count": WildlifeSighting.objects.count(),
        "conservation_project_count": ConservationProject.objects.count(),
        "ongoing_project_count": ConservationProject.objects.filter(
            status="ONGOING"
        ).count(),
        "population_survey_count": WildlifePopulationSurvey.objects.count(),

        # Farm statistics
        "farm_count": Farm.objects.count(),
        "active_farm_count": Farm.objects.filter(is_active=True).count(),
        "wildlife_monitoring_count": WildlifeMonitoring.objects.count(),
    }

    return render(request, "dashboard/index.html", context)
