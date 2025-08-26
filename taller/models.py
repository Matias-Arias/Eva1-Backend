from django.db import models
from django.core.validators import MaxValueValidator
from datetime import datetime

# Create your models here.

class Mecanico(models.Model):
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=50)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Vehiculo(models.Model):
    patente = models.CharField(max_length=20, unique=True)
    modelo = models.CharField(max_length=50)
    anio = models.PositiveIntegerField(
        validators=[MaxValueValidator(datetime.now().year)]
    )
    duenio = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.modelo} ({self.patente})"

class Procedimiento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    mecanico = models.ForeignKey(Mecanico, on_delete=models.CASCADE)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
