from django.test import TestCase
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.exceptions import ValidationError
from .models import Tour, Booking
from .services import create_booking
from .services import confirm_booking



User = get_user_model()


class BookingServiceTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )

        self.tour = Tour.objects.create(
            title='Test Tour',
            description='A test tour',
            price=100,
            capacity=10,
            start_date=timezone.now() + timedelta(days=10),
            end_date=timezone.now() + timedelta(days=15),
            is_active=True
        )

    def test_create_booking_as_pending(self):

        booking = create_booking(
            tour_id=self.tour.id,
            user=self.user,
            number_of_people=2
        )

        self.assertEqual(
            booking.status,
            Booking.Status.PENDING
        )

        self.assertEqual(
            booking.number_of_people,
            2
        )


def test_cannot_create_booking_for_inactive_tour(self):

    self.tour.is_active = False
    self.tour.save()

    with self.assertRaises(ValidationError):
        create_booking(
            tour_id=self.tour.id,
            user=self.user,
            number_of_people=2
        )


def test_cannot_create_booking_for_started_tour(self):

    self.tour.start_date = timezone.now() - timedelta(days=2)
    self.tour.save()

    with self.assertRaises(ValidationError):
        create_booking(
            tour_id=self.tour.id,
            user=self.user,
            number_of_people=2
        )

def test_confirm_booking(self):

    booking = create_booking(
        tour_id=self.tour.id,
        user=self.user,
        number_of_people=2
    )

    confirmed_booking = confirm_booking(
        booking_id=booking.id
    )

    self.assertEqual(
        confirmed_booking.status,
        Booking.Status.CONFIRMED
    )



def test_cannot_confirm_booking_over_capacity(self):

    booking1 = create_booking(
        tour_id=self.tour.id,
        user=self.user,
        number_of_people=7
    )

    booking2 = create_booking(
        tour_id=self.tour.id,
        user=self.user,
        number_of_people=5
    )

    confirm_booking(booking_id=booking1.id)

    with self.assertRaises(ValidationError):
        confirm_booking(booking_id=booking2.id)


