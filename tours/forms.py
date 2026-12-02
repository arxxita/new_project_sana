from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['number_of_people']
        labels = {
            'number_of_people': 'Number of People',
        }
        widgets = {
            'number_of_people': forms.NumberInput(attrs={
                'min': 1,
                'class': 'form-control',
            }),
        }