from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .models import Specialty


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
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')
