from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render

from .forms import AppointmentForm
from .models import Appointment


# 1. Liste des rendez-vous
@login_required
def ListAppointments(request):
    appointments = Appointment.objects.select_related('doctor', 'patient')
    return render(
        request, 'appointments/list_appointment.html',
        {'appointments': appointments}
    )


# 2. Détails d'un rendez-vous
@login_required
def DetailsAppointment(request, id):
    try:
        appointment = Appointment.objects.get(pk=id)
    except Appointment.DoesNotExist:
        raise Http404('Rendez-vous inexistant')
    return render(
        request, 'appointments/details_appointment.html',
        {'appointment': appointment}
    )


# 3. Ajouter un rendez-vous
@login_required
def AddAppointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('listAppointments')
    else:
        form = AppointmentForm()
    return render(
        request, 'appointments/form_appointment.html',
        {'form': form}
    )


# 4. Modifier un rendez-vous
@login_required
def UpdateAppointment(request, id):
    try:
        appointment = Appointment.objects.get(pk=id)
    except Appointment.DoesNotExist:
        raise Http404('Rendez-vous inexistant')
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('listAppointments')
    else:
        form = AppointmentForm(instance=appointment)
    return render(
        request, 'appointments/form_appointment.html',
        {'form': form, 'appointment': appointment}
    )


# 5. Supprimer un rendez-vous
@login_required
def DeleteAppointment(request, id):
    try:
        appointment = Appointment.objects.get(pk=id)
    except Appointment.DoesNotExist:
        raise Http404('Rendez-vous inexistant')
    if request.method == 'POST':
        appointment.delete()
        return redirect('listAppointments')
    return render(
        request, 'appointments/confirm_delete_appointment.html',
        {'appointment': appointment}
    )
