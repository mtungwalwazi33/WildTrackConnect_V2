
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.utils import timezone
from django.http import Http404

from .models import Booking
from apps.safari.models import SafariExperience


# CUSTOMER: View personal bookings
@login_required
def booking_list(request):
    bookings = Booking.objects.filter(
        customer=request.user
    ).select_related("experience")

    return render(
        request,
        "bookings/booking_list.html",
        {"bookings": bookings}
    )


# CUSTOMER: Create a safari reservation
@login_required
def booking_create(request):
    experiences = SafariExperience.objects.filter(
        available=True
    )

    if request.method == "POST":
        experience_id = request.POST.get("experience")
        booking_date = request.POST.get("booking_date")
        number_of_guests = request.POST.get("number_of_guests")
        special_requests = request.POST.get("special_requests", "")

        experience = get_object_or_404(
            SafariExperience,
            id=experience_id,
            available=True
        )

        try:
            guests = int(number_of_guests)

            if guests < 1 or guests > 50:
                raise ValueError

            booking = Booking.objects.create(
                customer=request.user,
                experience=experience,
                booking_date=booking_date,
                number_of_guests=guests,
                special_requests=special_requests,
            )

            messages.success(
                request,
                "Your safari booking request was submitted successfully."
            )

            return redirect(
                "bookings:booking_detail",
                booking_id=booking.id
            )

        except (ValueError, TypeError):
            messages.error(
                request,
                "Please enter a valid number of guests."
            )

    return render(
        request,
        "bookings/booking_create.html",
        {
            "experiences": experiences,
            "today": timezone.localdate(),
        }
    )


# CUSTOMER AND STAFF: View booking details
@login_required
def booking_detail(request, booking_id):
    booking = get_object_or_404(
        Booking.objects.select_related(
            "experience",
            "customer"
        ),
        id=booking_id
    )

    if not request.user.is_staff and booking.customer_id != request.user.id:
        raise Http404("Booking not found.")

    return render(
        request,
        "bookings/booking_detail.html",
        {"booking": booking}
    )


# STAFF: View all customer bookings
@staff_member_required
def booking_admin_list(request):
    bookings = Booking.objects.select_related(
        "customer",
        "experience"
    ).all()

    return render(
        request,
        "bookings/booking_admin.html",
        {
            "bookings": bookings,
            "pending_count": bookings.filter(status="PENDING").count(),
            "confirmed_count": bookings.filter(status="CONFIRMED").count(),
            "completed_count": bookings.filter(status="COMPLETED").count(),
            "cancelled_count": bookings.filter(status="CANCELLED").count(),
        }
    )


# STAFF: Update booking status
@staff_member_required
@require_POST
def booking_update_status(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    new_status = request.POST.get("status")
    allowed_statuses = dict(Booking.STATUS_CHOICES)

    if new_status not in allowed_statuses:
        messages.error(request, "Invalid booking status.")
        return redirect("bookings:booking_admin")

    booking.status = new_status
    booking.save(update_fields=["status", "updated_at"])

    messages.success(
        request,
        f"Booking #{booking.id} updated to {booking.get_status_display()}."
    )

    return redirect("bookings:booking_admin")
