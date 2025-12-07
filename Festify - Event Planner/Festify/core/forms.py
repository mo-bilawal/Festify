from django import forms
from .models import Booking, UserProfile, AdminProfile

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'contact', 'address', 'date', 'package', 'message']

class UserSignupForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['full_name', 'email', 'password']

class AdminSignupForm(forms.ModelForm):
    class Meta:
        model = AdminProfile
        fields = ['full_name', 'email', 'password']
