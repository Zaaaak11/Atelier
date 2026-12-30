from django.utils import timezone
from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ["id", "reason", "appointment_date", "duration_minutes",
                  "status", "doctor", "patient", "prescription"]

    # DRF n'appelle pas Appointment.clean() : on remet la règle ici
    def validate_appointment_date(self, value):
        if self.instance and self.instance.appointment_date == value:
            return value    # date non modifiée : un ancien RDV reste modifiable
        if value <= timezone.now():
            raise serializers.ValidationError("Le rendez-vous doit être futur.")
        return value
