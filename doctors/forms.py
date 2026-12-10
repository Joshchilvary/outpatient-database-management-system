# doctors/forms.py
from django import forms
from .models import Doctor

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['first_name', 'last_name', 'specialty', 'phone', 'email', 'available']
        widgets = {
            'available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }