from django.core.validators import MinValueValidator
from django.db import models


class Restaurante(models.Model):
    """Modelo independiente: configuración global (existe un solo registro)."""

    nombre_fantasia = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono_reservas = models.CharField(max_length=30)
    horario_atencion = models.CharField(max_length=100)
    logo = models.ImageField(upload_to="logos/", blank=True, null=True)
    abierto_ahora = models.BooleanField(default=True)

    class Meta:
        verbose_name = "restaurante"
        verbose_name_plural = "restaurante"

    def __str__(self):
        return self.nombre_fantasia


class Categoria(models.Model):
    """Modelo padre."""

    nombre = models.CharField(max_length=80, unique=True)
    icono = models.CharField(max_length=10, blank=True)
    orden = models.PositiveIntegerField(default=0)
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ["orden", "nombre"]

    def __str__(self):
        return self.nombre


class Plato(models.Model):
    """Modelo hijo: cada plato pertenece a una categoría."""

    codigo = models.CharField(max_length=30, unique=True)
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField()
    precio = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(0)]
    )
    imagen = models.ImageField(upload_to="platos/", blank=True, null=True)
    disponible = models.BooleanField(default=True)
    es_vegano = models.BooleanField(default=False)
    # PROTECT: no permite borrar una categoría que todavía tiene platos.
    categoria = models.ForeignKey(
        Categoria, on_delete=models.PROTECT, related_name="platos"
    )

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
