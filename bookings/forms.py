from django import forms
from .models import Booking
from django.contrib.admin import widgets
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['room', 'date', 'start_time', 'end_time']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'placeholder': 'Select a date'}),
            'start_time': forms.TimeInput(attrs={'type': 'time', 'placeholder': 'Select a starting time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time', 'placeholder': 'Select an ending time'}),
        }
     
