from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Farm, Habitat, WildlifeMonitoring
from .forms import FarmForm, HabitatForm, WildlifeMonitoringForm
from .permissions import get_accessible_farms, can_manage_farm


@login_required
def farm_dashboard(request):
    user = request.user

    if user.is_staff or user.is_superuser:
        farms = Farm.objects.all()
    elif getattr(user, "role", None) == "FARM_OWNER":
        farms = Farm.objects.filter(owner=user)
    elif getattr(user, "role", None) == "FARM_MANAGER":
        farms = Farm.objects.filter(manager=user)
    else:
        raise PermissionDenied

    active_farms = farms.filter(is_active=True)
    total_area = farms.aggregate(total=Sum("area_hectares"))["total"] or 0
    habitats = Habitat.objects.filter(farm__in=farms)
    monitoring_records = WildlifeMonitoring.objects.filter(farm__in=farms)

    recent_observations = (
        monitoring_records
        .select_related("farm", "species")
        .order_by("-monitoring_date")[:5]
    )

    context = {
        "total_farms": farms.count(),
        "active_farms": active_farms.count(),
        "total_area": total_area,
        "total_habitats": habitats.count(),
        "total_monitoring_records": monitoring_records.count(),
        "recent_observations": recent_observations,
        "farms": farms.order_by("name"),
    }

    return render(request, "farm/dashboard.html", context)


@login_required
def farm_create(request):
    user = request.user
    role = getattr(user, "role", None)

    if not (user.is_staff or user.is_superuser or role == "FARM_OWNER"):
        raise PermissionDenied

    form = FarmForm(request.POST or None, request.FILES or None)

    if role == "FARM_OWNER" and not user.is_staff and not user.is_superuser:
        form.fields["owner"].queryset = (
            form.fields["owner"].queryset.filter(pk=user.pk)
        )
        form.fields["owner"].initial = user.pk

    if request.method == "POST":
        if form.is_valid():
            farm = form.save()
            messages.success(request, f"{farm.name} was registered successfully.")
            return redirect("farm:dashboard")

        messages.error(
            request,
            "Please correct the errors in the farm registration form.",
        )

    return render(request, "farm/farm_form.html", {
        "form": form,
        "page_title": "Register New Farm",
    })


@login_required
def farm_detail(request, pk):
    farms = get_accessible_farms(request.user)
    farm = get_object_or_404(farms.prefetch_related("habitats"), pk=pk)

    return render(request, "farm/farm_detail.html", {"farm": farm})


@login_required
def farm_update(request, pk):
    farms = get_accessible_farms(request.user)
    farm = get_object_or_404(farms, pk=pk)

    if not can_manage_farm(request.user, farm):
        raise PermissionDenied

    form = FarmForm(
        request.POST or None,
        request.FILES or None,
        instance=farm,
    )

    if not request.user.is_staff and not request.user.is_superuser:
        form.fields["owner"].disabled = True

    if getattr(request.user, "role", None) == "FARM_MANAGER":
        form.fields["manager"].disabled = True

    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Farm information updated successfully.")
            return redirect("farm:detail", pk=farm.pk)

        messages.error(
            request,
            "Please correct the errors in the farm update form.",
        )

    return render(request, "farm/farm_form.html", {
        "form": form,
        "page_title": "Update Farm",
        "farm": farm,
    })


@login_required
@require_POST
def farm_toggle_status(request, pk):
    farms = get_accessible_farms(request.user)
    farm = get_object_or_404(farms, pk=pk)

    if not can_manage_farm(request.user, farm):
        raise PermissionDenied

    farm.is_active = not farm.is_active
    farm.save(update_fields=["is_active", "updated_at"])

    messages.success(request, f"{farm.name} status updated successfully.")
    return redirect("farm:detail", pk=farm.pk)


@login_required
def habitat_list(request):
    farms = get_accessible_farms(request.user)
    habitats = (
        Habitat.objects
        .filter(farm__in=farms)
        .select_related("farm")
        .order_by("farm__name", "name")
    )

    return render(request, "farm/habitat_list.html", {
        "habitats": habitats,
        "farms": farms.order_by("name"),
    })


@login_required
def habitat_create(request, farm_pk):
    farms = get_accessible_farms(request.user)
    farm = get_object_or_404(farms, pk=farm_pk)

    if not can_manage_farm(request.user, farm):
        raise PermissionDenied

    form = HabitatForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            habitat = form.save(commit=False)
            habitat.farm = farm
            habitat.save()

            messages.success(request, f"{habitat.name} was added successfully.")
            return redirect("farm:detail", pk=farm.pk)

        messages.error(
            request,
            "Habitat could not be saved. Please check the highlighted fields.",
        )

    return render(request, "farm/habitat_form.html", {
        "form": form,
        "farm": farm,
        "page_title": "Add Habitat",
    })


@login_required
def habitat_detail(request, pk):
    farms = get_accessible_farms(request.user)

    habitat = get_object_or_404(
        Habitat.objects.select_related("farm").filter(farm__in=farms),
        pk=pk,
    )

    return render(request, "farm/habitat_detail.html", {
        "habitat": habitat,
    })


@login_required
def monitoring_overview(request):
    farms = get_accessible_farms(request.user)
    records = (
        WildlifeMonitoring.objects
        .filter(farm__in=farms)
        .select_related("farm", "species", "habitat", "observed_by")
        .order_by("-monitoring_date")
    )

    total_animals_recorded = records.aggregate(
        total=Sum("population_count")
    )["total"] or 0

    return render(request, "farm/monitoring_overview.html", {
        "farms": farms.order_by("name"),
        "records": records,
        "total_observations": records.count(),
        "total_animals_recorded": total_animals_recorded,
    })


@login_required
def monitoring_list(request, farm_pk):
    farms = get_accessible_farms(request.user)
    farm = get_object_or_404(farms, pk=farm_pk)

    records = (
        WildlifeMonitoring.objects
        .filter(farm=farm)
        .select_related("species", "habitat", "observed_by")
        .order_by("-monitoring_date")
    )

    total_observations = records.count()
    total_animals_recorded = records.aggregate(
        total=Sum("population_count")
    )["total"] or 0

    return render(request, "farm/monitoring_list.html", {
        "farm": farm,
        "records": records,
        "total_observations": total_observations,
        "total_animals_recorded": total_animals_recorded,
    })


@login_required
def monitoring_create(request, farm_pk):
    farms = get_accessible_farms(request.user)
    farm = get_object_or_404(farms, pk=farm_pk)

    if not can_manage_farm(request.user, farm):
        raise PermissionDenied

    form = WildlifeMonitoringForm(
        request.POST or None,
        farm=farm,
    )

    if request.method == "POST":
        if form.is_valid():
            record = form.save(commit=False)
            record.farm = farm
            record.observed_by = request.user
            record.save()

            messages.success(request, "Wildlife observation recorded successfully.")
            return redirect("farm:monitoring_list", farm_pk=farm.pk)

        messages.error(
            request,
            "Please correct the errors in the monitoring form.",
        )

    return render(request, "farm/monitoring_form.html", {
        "form": form,
        "farm": farm,
        "page_title": "Record Wildlife Observation",
    })


@login_required
def monitoring_detail(request, pk):
    farms = get_accessible_farms(request.user)

    record = get_object_or_404(
        WildlifeMonitoring.objects
        .select_related("farm", "habitat", "species", "observed_by")
        .filter(farm__in=farms),
        pk=pk,
    )

    return render(request, "farm/monitoring_detail.html", {
        "record": record,
    })