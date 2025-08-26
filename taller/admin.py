from django.contrib import admin
from .models import Mecanico, Vehiculo, Procedimiento

# Register your models here.
@admin.register(Mecanico)
class MecanicoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'contacto', 'especialidad')
    search_fields = ('nombre', 'especialidad')
    list_filter = ('especialidad',)

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('patente', 'modelo', 'anio', 'duenio')
    search_fields = ('patente', 'modelo', 'duenio')
    list_filter = ('anio', 'modelo')

@admin.register(Procedimiento)
class ProcedimientoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'mecanico', 'vehiculo')
    search_fields = ('nombre', 'mecanico__nombre', 'vehiculo__patente')
    list_filter = ('mecanico',)
