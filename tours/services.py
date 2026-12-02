from django.db import transaction
from django.core.exceptions import ValidationError
from .models import Tour, Booking
from django.utils import timezone


@transaction.atomic
def create_booking(*, tour_id, user, number_of_people):
    tour = Tour.objects.get(id=tour_id)

    if not tour.is_active:
        raise ValidationError('This tour is not active.')

    if tour.start_date <= timezone.now():
        raise ValidationError('This tour has already started.')

    booking = Booking(
        tour=tour,
        user=user,
        number_of_people=number_of_people,
        status=Booking.Status.PENDING
    )

    booking.full_clean()
    booking.save()

    return booking


@transaction.atomic
def confirm_booking(*, booking_id):

    booking_ref = Booking.objects.only('tour_id').get(id=booking_id)

    tour = Tour.objects.select_for_update().get(
        id=booking_ref.tour_id
    )

    booking = Booking.objects.select_for_update().get(
        id=booking_id
    )

    if booking.status == Booking.Status.CONFIRMED:
        return booking

    if booking.status == Booking.Status.CANCELLED:
        raise ValidationError(
            'Cancelled bookings cannot be confirmed.'
        )

    if not tour.is_active:
        raise ValidationError('This tour is not active.')

    if tour.start_date <= timezone.now():
        raise ValidationError('This tour has already started.')

    booking.full_clean()

    if booking.number_of_people > tour.remaining_capacity:
        raise ValidationError(
            'Not enough capacity available for this booking.'
        )

    tour.remaining_capacity -= booking.number_of_people
    tour.save(update_fields=['remaining_capacity'])

    booking.status = Booking.Status.CONFIRMED
    booking.save(update_fields=['status', 'updated_at'])

    return booking


@transaction.atomic
def cancel_booking(*, booking_id):

    booking_ref = Booking.objects.only('tour_id').get(id=booking_id)

    tour = Tour.objects.select_for_update().get(
        id=booking_ref.tour_id
    )

    booking = Booking.objects.select_for_update().get(
        id=booking_id
    )

    if booking.status == Booking.Status.CANCELLED:
        return booking

    if booking.status == Booking.Status.CONFIRMED:
        tour.remaining_capacity = min(
            tour.capacity,
            tour.remaining_capacity + booking.number_of_people
        )

        tour.save(update_fields=['remaining_capacity'])

    booking.status = Booking.Status.CANCELLED
    booking.save(update_fields=['status', 'updated_at'])

    return booking