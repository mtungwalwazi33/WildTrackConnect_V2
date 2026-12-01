
from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'experience',
        'booking_date',
        'number_of_guests',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'booking_date',
        'created_at',
    )

    search_fields = (
        'customer__username',
        'customer__email',
        'experience__name',
    )

    list_editable = ('status',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)
