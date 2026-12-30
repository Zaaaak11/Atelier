from django.urls import include, path

from .views import Home, DetailsSpecialty, ListSpecialtyView, AddSpecialtyView, UpdateSpecialityView, \
    DeleteSpecialityView, ListPatient, MesRdvs, PatientCreationView
from django.contrib.auth.views import (LoginView, LogoutView)


from rest_framework.routers import DefaultRouter
from AppointmentApp.views_api import AppointmentViewSet
from .views_api import DoctorViewSet, PatientViewSet, SpecialityViewSet


router = DefaultRouter()
router.register("specialities", SpecialityViewSet)
router.register("doctors", DoctorViewSet)
router.register("patients", PatientViewSet)
router.register("appointments", AppointmentViewSet)
urlpatterns = [

    path("api/", include(router.urls)),
    path('home/', Home, name='home'),
    path('home/<str:name>/', Home, name='homeName'),
    # FBV : path('specialties/', ListSpecialties, name='listSpecialties'),
    path('specialties/', ListSpecialtyView.as_view(), name='listSpecialties'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),

    path('specialties/<int:pk>/update/', UpdateSpecialityView.as_view(), name='updateSpeciality'),

    path('specialties/<int:pk>/delete/',DeleteSpecialityView.as_view(),name='deleteSpeciality'),



    path('patients/', ListPatient.as_view(),name='listepatients'),
    path('patients/<int:user_id>/rendezvous/',MesRdvs.as_view(),name='listeRendezVousByPatient'),
    path('login/', LoginView.as_view(template_name='accounts/login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(),name='logout'),
    path("patients/register/",
    PatientCreationView.as_view(),
    name="createpatient"),

]
