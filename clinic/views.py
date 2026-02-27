from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient, Appointment
from .forms import PatientForm, AppointmentForm

def home(request):
    return render(request, 'home.html')


# CREATE Patient
def add_patient(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'add_patient.html', {'form': form})


# READ Patients
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})


# CREATE Appointment
def book_appointment(request):
    form = AppointmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('appointment_list')
    return render(request, 'book_appointment.html', {'form': form})


# READ Appointments
def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointment_list.html', {'appointments': appointments})


# UPDATE Appointment
def update_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    form = AppointmentForm(request.POST or None, instance=appointment)
    if form.is_valid():
        form.save()
        return redirect('appointment_list')
    return render(request, 'update_appointment.html', {'form': form})


# DELETE Appointment
def delete_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == "POST":
        appointment.delete()
        return redirect('appointment_list')
    return render(request, 'delete_appointment.html', {'appointment': appointment})