from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser
from .models import Doctor, Patient, Specialty
from .serializers import (
    DoctorSerializer, PatientSerializer, SpecialitySerializer
)


class SpecialityViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialitySerializer


# Comptes et données personnelles : réservé aux administrateurs (is_staff)
class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.prefetch_related("specialties")
    serializer_class = DoctorSerializer
    permission_classes = [IsAdminUser]


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAdminUser]
