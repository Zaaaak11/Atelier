from django import forms
from .models import Specialty
from django.contrib.auth.forms import UserCreationForm
from .models import Patient
class SpecialityForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ["name"]
        labels = {"name": "Nom de la spécialité"}
        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Ex. Cardiologie"
            })
        }


class InscriptionPatientForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = ["username", "email", "password1",
        "password2", "phone", "national_id",
        "birth_date"]
        labels = {
            "username": "Nom d’utilisateur"
        }
        widgets = {
            "birth_date": forms.DateInput(
                attrs={"type": "date"}
            )
        }