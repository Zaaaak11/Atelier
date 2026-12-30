from rest_framework import viewsets
from .models import Specialty
from .serializers import SpecialitySerializer


class SpecialityViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialitySerializer
