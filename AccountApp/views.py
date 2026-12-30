from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from django.views.generic import UpdateView
from .models import Specialty
from django.views.generic import DeleteView
from .models import Patient
from django.shortcuts import get_object_or_404
from AppointmentApp.models import Appointment
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import SpecialityForm
from django.views.generic import CreateView
from .forms import InscriptionPatientForm
# --- FBV (Function-Based Views) ---

# Étapes 4 et 6 : première View, avec paramètre optionnel dans l'URL
def Home(request, name=None):
    if name:
        return HttpResponse(f'Hello, {name}!')
    return HttpResponse('Hello, welcome to the Home page!')


# Étape 7B : version FBV de la liste (remplacée dans urls.py par ListSpecialtyView)
def ListSpecialties(request):
    specialties = Specialty.objects.all()
    return render(
        request, 'accounts/list_specialty.html',
        {'specialties': specialties}
    )


# Étape 8A : détails d'une spécialité
def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request,
                  'accounts/details_specialty.html',
                  {'specialty': specialty})


# --- CBV (Class-Based Views / Generic Views) ---

# Étape 10 : ListView
class ListSpecialtyView(ListView):
    model = Specialty
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'


# Étape 11 : CreateView
class AddSpecialtyView(CreateView):
    model = Specialty
    form_class = SpecialityForm
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')




class UpdateSpecialityView(UpdateView):
    model = Specialty
    form_class = SpecialityForm
    template_name = "accounts/form.html"
    success_url = reverse_lazy("listSpecialties")

class DeleteSpecialityView(DeleteView):
    model = Specialty
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')



class MesRdvs(LoginRequiredMixin,ListView):
    context_object_name = 'listeRendezVousByPatient'
    template_name ='accounts/RendezVousbyPatient.html'

    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(
            patient=self.patient).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context



class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'



class PatientCreationView(CreateView):
    model = Patient
    form_class = InscriptionPatientForm
    template_name = "accounts/patient_form.html"
    success_url = reverse_lazy("login")