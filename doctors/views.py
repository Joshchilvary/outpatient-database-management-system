# doctors/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Doctor
from .forms import DoctorForm
from outpatient_system.utils import user_is_admin, user_is_staff

@login_required
def add_doctor(request):
    # Only admin can add doctors
    if not user_is_admin(request.user):
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("Only administrators can add doctors.")

    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('doctors:doctor_list')
    else:
        form = DoctorForm()
    return render(request, 'doctors/add.html', {'form': form})

@login_required
def edit_doctor(request, doctor_id):
    # Both admin and staff can update availability
    if not (user_is_admin(request.user) or user_is_staff(request.user)):
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("You don't have permission to edit doctor details.")

    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('doctors:doctor_list')
    else:
        form = DoctorForm(instance=doctor)
    return render(request, 'doctors/edit.html', {'form': form, 'doctor': doctor})

@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors/list.html', {
        'doctors': doctors,
        'can_add_doctor': user_is_admin(request.user),
        'can_edit_doctor': user_is_admin(request.user) or user_is_staff(request.user),
    })