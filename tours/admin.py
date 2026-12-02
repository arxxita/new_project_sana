from django.contrib import admin
from .models import Tour
from .models import Booking
from .services import confirm_booking, cancel_booking
from django.core.exceptions import ValidationError

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'package_type',
        'price',
        'capacity',
        'remaining_capacity',
        'start_date',
        'end_date',
        'is_active',
    )

    list_filter = ('package_type', 'is_active', 'start_date')

    search_fields = ('title', 'description')

    ordering = ('start_date',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    
    @admin.action(description='Confirm selected bookings')
    def confirm_selected_bookings(self, request, queryset):

        for booking in queryset:
            try:
                confirm_booking(booking_id=booking.id)

                self.message_user(
                    request,
                    f'Booking #{booking.id} confirmed successfully.'
                )

            except ValidationError as error:
                self.message_user(
                    request,
                    f'Booking #{booking.id}: {error}',
                    level='ERROR'
                )

    @admin.action(description='Cancel selected bookings')
    def cancel_selected_bookings(self, request, queryset):

        for booking in queryset:
            try:
                cancel_booking(booking_id=booking.id)

                self.message_user(
                    request,
                    f'Booking #{booking.id} cancelled successfully.'
                )

            except ValidationError as error:
                self.message_user(
                    request,
                    f'Booking #{booking.id}: {error}',
                    level='ERROR'
                )


    list_display = (
        'id',
        'tour',
        'user',
        'number_of_people',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')
    search_fields = ('tour__title', 'user__username')
    ordering = ('-created_at',)    
    readonly_fields = ('status',)
    actions = ['confirm_selected_bookings','cancel_selected_bookings',]