from django.contrib.auth.hashers import make_password
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Doctor, Patient, Specialty


class SpecialitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = "__all__"


# Partie commune : un médecin et un patient sont tous les deux des User
class UserSerializer(serializers.ModelSerializer):
    def validate_password(self, value):
        validate_password(value)      # règles de AUTH_PASSWORD_VALIDATORS
        return make_password(value)   # jamais de mot de passe en clair en base


class DoctorSerializer(UserSerializer):
    class Meta:
        model = Doctor
        fields = ["id", "username", "password", "first_name", "last_name",
                  "email", "phone", "license_number", "specialties"]
        # write_only : on peut l'envoyer, l'API ne le renvoie jamais
        extra_kwargs = {"password": {"write_only": True}}


class PatientSerializer(UserSerializer):
    class Meta:
        model = Patient
        fields = ["id", "username", "password", "first_name", "last_name",
                  "email", "phone", "national_id", "birth_date"]
        extra_kwargs = {"password": {"write_only": True}}
