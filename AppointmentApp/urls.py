from django.urls import path

from .views import (
    ListAppointments, DetailsAppointment, AddAppointment,
    UpdateAppointment, DeleteAppointment,
)

urlpatterns = [
    path('appointments/', ListAppointments, name='listAppointments'),
    path('appointments/create/', AddAppointment, name='createAppointment'),
    path('appointments/<int:id>/', DetailsAppointment, name='detailsAppointment'),
    path('appointments/<int:id>/update/', UpdateAppointment, name='updateAppointment'),
    path('appointments/<int:id>/delete/', DeleteAppointment, name='deleteAppointment'),
]
