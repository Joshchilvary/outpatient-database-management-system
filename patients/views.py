from django.shortcuts import render, redirect
from .models import Patient
from .forms import PatientForm   # we will create this next
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Patient
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from outpatient_system.utils import user_is_admin, user_is_staff

def home(request):
    return render(request, 'patients/home.html')

@login_required
def register_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patients:patient_list')
    else:
        form = PatientForm()
    return render(request, 'patients/register.html', {'form': form})

@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patients/list.html', {'patients': patients})

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # ✅ Correct way
            return redirect('dashboard')
        else:
            return render(request, 'patients/login.html', {'error': 'Invalid credentials'})
    return render(request, 'patients/login.html')


@require_POST
@login_required
def logout_view(request):
    logout(request)  # This properly clears session and auth
    return redirect('home')


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from django.utils.timezone import now

@login_required
def dashboard(request):
    # Patient count
    patient_count = Patient.objects.count()

    # Doctor stats
    doctor_count = Doctor.objects.count()
    available_doctors = Doctor.objects.filter(available=True).count()

    # Appointment stats
    total_appointments = Appointment.objects.count()
    scheduled_count = Appointment.objects.filter(status='Scheduled').count()
    completed_count = Appointment.objects.filter(status='Completed').count()
    cancelled_count = Appointment.objects.filter(status='Cancelled').count()

    # Upcoming appointments (only scheduled, today and future)
    upcoming_appointments = Appointment.objects.filter(
        appointment_date__gte=now().date(),
        status='Scheduled'
    ).order_by('appointment_date', 'appointment_time')[:5]

    context = {
        'patient_count': patient_count,
        'doctor_count': doctor_count,
        'available_doctors': available_doctors,
        'total_appointments': total_appointments,
        'scheduled_count': scheduled_count,
        'completed_count': completed_count,
        'cancelled_count': cancelled_count,
        'upcoming_appointments': upcoming_appointments,
        'can_manage_patients': user_is_staff(request.user),
        'can_add_doctors': user_is_admin(request.user),
    }
    return render(request, 'patients/dashboard.html', context)


# patients/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Patient
from .forms import PatientForm
from outpatient_system.utils import user_is_staff

# ... your other views (home, login, logout, dashboard) stay unchanged ...

@login_required
@user_passes_test(user_is_staff, login_url='/')
def register_patient(request):
    patient_id = request.GET.get('edit')
    patient = None
    if patient_id:
        patient = get_object_or_404(Patient, id=patient_id)

    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('patients:patient_list')
    else:
        form = PatientForm(instance=patient)

    return render(request, 'patients/register.html', {
        'form': form,
        'editing': patient is not None
    })

@login_required
@user_passes_test(user_is_staff, login_url='/')
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patients/list.html', {
        'patients': patients,
        'can_manage_patients': user_is_staff(request.user),
    })
