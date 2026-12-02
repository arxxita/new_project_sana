from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Tour
from .forms import BookingForm
from .services import create_booking


def tour_list(request):
    tours = Tour.objects.filter(
        is_active=True,
        start_date__gt=timezone.now()
    ).order_by('start_date')

    return render(request, 'website/tours.html', {'tours': tours})


@login_required
def booking_create(request, tour_id):
    tour = get_object_or_404(
        Tour,
        id=tour_id,
        is_active=True
    )

    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            try:
                create_booking(
                    tour_id=tour.id,
                    user=request.user,
                    number_of_people=form.cleaned_data['number_of_people']
                )

                messages.success(
                    request,
                    'Your booking request has been submitted successfully.'
                )

                return redirect('website:index')

            except ValidationError as error:
                form.add_error(None, error)

    else:
        form = BookingForm()

    return render(
        request,
        'tours/booking_form.html',
        {'tour': tour, 'form': form}
    )