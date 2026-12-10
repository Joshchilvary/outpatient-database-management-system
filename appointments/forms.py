# appointments/forms.py
from django import forms
from django.core.exceptions import ValidationError
from .models import Appointment
from doctors.models import Doctor  # 👈 Add this import

class AppointmentForm(forms.ModelForm):
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        input_formats=['%Y-%m-%d']
    )
    appointment_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time', 'step': 900}),  # 15-min intervals
        input_formats=['%H:%M']
    )

    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'appointment_date', 'appointment_time', 'reason', 'status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # ✅ Only show doctors who are marked as available
        self.fields['doctor'].queryset = Doctor.objects.filter(available=True)

    def clean(self):
        cleaned_data = super().clean()
        doctor = cleaned_data.get('doctor')
        date = cleaned_data.get('appointment_date')
        time = cleaned_data.get('appointment_time')

        if doctor and date and time:
            # Check for existing appointments with same doctor, date, and time
            conflicting = Appointment.objects.filter(
                doctor=doctor,
                appointment_date=date,
                appointment_time=time,
                status__in=['Scheduled', 'Confirmed']  # Only active appointments
            )
            # Exclude current appointment if editing
            if self.instance and self.instance.pk:
                conflicting = conflicting.exclude(pk=self.instance.pk)

            if conflicting.exists():
                raise ValidationError(
                    f"Dr. {doctor.last_name} is already booked at {time} on {date}."
                )