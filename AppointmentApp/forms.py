from django import forms

from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'reason', 'appointment_date', 'duration_minutes',
            'status', 'doctor', 'patient', 'prescription',
        ]
        labels = {
            'reason': 'Motif',
            'appointment_date': 'Date et heure',
            'duration_minutes': 'Durée (minutes)',
            'status': 'Statut',
            'doctor': 'Médecin',
            'patient': 'Patient',
            'prescription': 'Ordonnance (PDF)',
        }
        widgets = {
            # Affiche un calendrier dans le navigateur
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M:%S',
            ),
        }

    def clean_appointment_date(self):
        # Date non modifiée : garder la valeur exacte de la base,
        # pour qu'un ancien RDV reste modifiable (voir Appointment.clean)
        if self.instance.pk and 'appointment_date' not in self.changed_data:
            return self.instance.appointment_date
        return self.cleaned_data['appointment_date']
