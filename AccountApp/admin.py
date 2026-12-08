from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Specialty


class PasswordHashAdmin(admin.ModelAdmin):
    """Hache le mot de passe à la création (Séance 4, étape 3A)."""

    def get_readonly_fields(self, request, obj=None):
        # En modification, le champ password (empreinte) n'est pas éditable.
        if obj:
            return ('password',)
        return ()

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


@admin.register(Doctor)
class DoctorAdmin(PasswordHashAdmin):
    list_display = ('username', 'first_name', 'last_name', 'license_number', 'phone')


@admin.register(Patient)
class PatientAdmin(PasswordHashAdmin):
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'birth_date')


admin.site.register(User)
admin.site.register(Specialty)
