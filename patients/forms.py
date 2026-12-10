from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    date_of_birth = forms.DateField(
        widget=forms.DateInput(
            attrs={
                'type': 'date',     # renders an HTML5 date picker
                'placeholder': 'YYYY-MM-DD'
            }
        ),
        input_formats=['%Y-%m-%d']  # matches HTML5 date input
    )

    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'date_of_birth', 'gender', 'phone', 'address']
