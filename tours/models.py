from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.conf import settings


class Tour(models.Model):

    class PackageType(models.TextChoices):
        LUXURY = 'luxury', 'Luxury Packages'
        CHEAP = 'cheap', 'Cheap Packages'
        CAMPING = 'camping', 'Camping Packages'

    title = models.CharField(max_length=200)

    package_type = models.CharField(
        max_length=20,
        choices=PackageType.choices,
        default=PackageType.CHEAP
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    capacity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    remaining_capacity = models.PositiveIntegerField(default=0)

    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['start_date']
        verbose_name = 'Tour'
        verbose_name_plural = 'Tours'

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()

        if (
            self.start_date
            and self.end_date
            and self.end_date <= self.start_date
        ):
            raise ValidationError({
                'end_date': 'End date must be later than start date.'
            })

    def save(self, *args, **kwargs):
        if self._state.adding:
            self.remaining_capacity = self.capacity

        self.full_clean()
        super().save(*args, **kwargs)


class Booking(models.Model):

    tour = models.ForeignKey(
        Tour,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    number_of_people = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        CANCELLED = 'cancelled', 'Cancelled'

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user} - {self.tour}"

    def clean(self):
        super().clean()

        if self.tour_id and self.number_of_people:
            if self.number_of_people > self.tour.capacity:
                raise ValidationError({
                    'number_of_people': (
                        'Number of people exceeds tour capacity.'
                    )
                })