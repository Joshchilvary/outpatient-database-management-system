from django.shortcuts import render, redirect
from .models import Appointment
from .forms import AppointmentForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Appointment

@login_required
def schedule_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('appointments:appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'appointments/schedule.html', {'form': form})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Appointment

@login_required
def appointment_list(request):
    # Get all appointments
    appointments = Appointment.objects.select_related('patient', 'doctor').all()

    # Separate active vs inactive
    active_appointments = appointments.filter(status__in=['Scheduled', 'Confirmed'])
    inactive_appointments = appointments.filter(status__in=['Completed', 'Cancelled'])

    # Combine: active first, then inactive
    ordered_appointments = list(active_appointments) + list(inactive_appointments)

    return render(request, 'appointments/list.html', {
        'appointments': ordered_appointments,
        'active_count': active_appointments.count(),
        'inactive_count': inactive_appointments.count(),
    })


from django.shortcuts import get_object_or_404, redirect, render
from .models import Appointment
from .forms import AppointmentForm

@login_required
def edit_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('appointments:appointment_list')
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'appointments/edit.html', {'form': form, 'appointment': appointment})



from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Appointment

@login_required
@require_POST
def delete_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # Only allow deletion if status is Completed or Cancelled
    if appointment.status not in ['Completed', 'Cancelled']:
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Only completed or cancelled appointments can be deleted.")

    appointment.delete()
    return redirect('appointments:appointment_list')