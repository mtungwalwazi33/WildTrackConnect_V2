
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import (
    WildlifeSpecies,
    WildlifeSighting,
    ConservationProject,
    WildlifePopulationSurvey,
)

from .forms import (
    WildlifeSpeciesForm,
    WildlifeSightingForm,
    ConservationProjectForm,
    WildlifePopulationSurveyForm,
)


# =====================================================
# MAIN CONSERVATION DASHBOARD
# =====================================================

@staff_member_required
def conservation_dashboard(request):
    species = WildlifeSpecies.objects.all()
    sightings = WildlifeSighting.objects.select_related("species").all()
    projects = ConservationProject.objects.all()
    surveys = WildlifePopulationSurvey.objects.all()

    context = {
        "total_species": species.count(),
        "total_sightings": sightings.count(),
        "total_projects": projects.count(),
        "ongoing_projects": projects.filter(status="ONGOING").count(),
        "total_population_surveys": surveys.count(),
        "recent_sightings": sightings[:5],
        "recent_projects": projects[:5],
        "species_list": species[:6],
        "recent_surveys": surveys.select_related("species")[:5],
    }

    return render(request, "conservation/dashboard.html", context)


# =====================================================
# WILDLIFE SPECIES
# =====================================================

@staff_member_required
def species_list(request):
    return render(request, "conservation/management_list.html", {
        "page_title": "Wildlife Species",
        "page_description": "Manage registered wildlife species.",
        "items": WildlifeSpecies.objects.all(),
        "section": "species",
    })


@staff_member_required
def species_create(request):
    form = WildlifeSpeciesForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Wildlife species registered successfully."
        )
        return redirect("conservation:species_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Register Wildlife Species",
        "section": "species",
    })


@staff_member_required
def species_update(request, pk):
    item = get_object_or_404(WildlifeSpecies, pk=pk)

    form = WildlifeSpeciesForm(
        request.POST or None,
        request.FILES or None,
        instance=item
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Wildlife species updated successfully."
        )
        return redirect("conservation:species_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Update Wildlife Species",
        "section": "species",
    })


@staff_member_required
@require_POST
def species_delete(request, pk):
    item = get_object_or_404(WildlifeSpecies, pk=pk)
    item.delete()

    messages.success(request, "Wildlife species deleted.")

    return redirect("conservation:species_list")


# =====================================================
# WILDLIFE SIGHTINGS
# =====================================================

@staff_member_required
def sighting_list(request):
    sightings = WildlifeSighting.objects.select_related("species").all()

    return render(request, "conservation/management_list.html", {
        "page_title": "Wildlife Sightings",
        "page_description": "Review recorded wildlife sightings.",
        "items": sightings,
        "section": "sightings",
    })


@staff_member_required
def sighting_create(request):
    form = WildlifeSightingForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Wildlife sighting recorded successfully."
        )
        return redirect("conservation:sighting_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Record Wildlife Sighting",
        "section": "sightings",
    })


@staff_member_required
def sighting_update(request, pk):
    item = get_object_or_404(WildlifeSighting, pk=pk)

    form = WildlifeSightingForm(
        request.POST or None,
        instance=item
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Wildlife sighting updated."
        )
        return redirect("conservation:sighting_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Update Wildlife Sighting",
        "section": "sightings",
    })


@staff_member_required
@require_POST
def sighting_delete(request, pk):
    item = get_object_or_404(WildlifeSighting, pk=pk)
    item.delete()

    messages.success(request, "Wildlife sighting deleted.")

    return redirect("conservation:sighting_list")


# =====================================================
# CONSERVATION PROJECTS
# =====================================================

@staff_member_required
def project_list(request):
    projects = ConservationProject.objects.all()

    return render(request, "conservation/management_list.html", {
        "page_title": "Conservation Projects",
        "page_description": "Manage conservation initiatives and progress.",
        "items": projects,
        "section": "projects",
    })


@staff_member_required
def project_create(request):
    form = ConservationProjectForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Conservation project created successfully."
        )
        return redirect("conservation:project_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Create Conservation Project",
        "section": "projects",
    })


@staff_member_required
def project_update(request, pk):
    item = get_object_or_404(ConservationProject, pk=pk)

    form = ConservationProjectForm(
        request.POST or None,
        instance=item
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Conservation project updated."
        )
        return redirect("conservation:project_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Update Conservation Project",
        "section": "projects",
    })


@staff_member_required
@require_POST
def project_delete(request, pk):
    item = get_object_or_404(ConservationProject, pk=pk)
    item.delete()

    messages.success(request, "Conservation project deleted.")

    return redirect("conservation:project_list")


# =====================================================
# WILDLIFE POPULATION SURVEYS
# =====================================================

@staff_member_required
def population_survey_list(request):
    surveys = WildlifePopulationSurvey.objects.select_related(
        "species"
    ).all()

    return render(
        request,
        "conservation/population_survey_list.html",
        {
            "items": surveys,
        }
    )


@staff_member_required
def population_survey_create(request):
    form = WildlifePopulationSurveyForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()

        messages.success(
            request,
            "Wildlife population survey recorded successfully."
        )

        return redirect("conservation:population_survey_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Record Population Survey",
        "section": "population_surveys",
    })


@staff_member_required
def population_survey_update(request, pk):
    survey = get_object_or_404(
        WildlifePopulationSurvey,
        pk=pk
    )

    form = WildlifePopulationSurveyForm(
        request.POST or None,
        instance=survey
    )

    if request.method == "POST" and form.is_valid():
        form.save()

        messages.success(
            request,
            "Population survey updated successfully."
        )

        return redirect("conservation:population_survey_list")

    return render(request, "conservation/object_form.html", {
        "form": form,
        "page_title": "Update Population Survey",
        "section": "population_surveys",
    })


@staff_member_required
@require_POST
def population_survey_delete(request, pk):
    survey = get_object_or_404(
        WildlifePopulationSurvey,
        pk=pk
    )

    survey.delete()

    messages.success(
        request,
        "Population survey deleted successfully."
    )

    return redirect("conservation:population_survey_list")
