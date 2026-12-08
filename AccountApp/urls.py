from django.urls import path
from .views import Home, DetailsSpecialty, ListSpecialtyView, AddSpecialtyView

urlpatterns = [
    path('home/', Home, name='home'),
    path('home/<str:name>/', Home, name='homeName'),
    # FBV : path('specialties/', ListSpecialties, name='listSpecialties'),
    path('specialties/', ListSpecialtyView.as_view(), name='listSpecialties'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),
]
