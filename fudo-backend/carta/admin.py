from django.contrib import admin

from .models import Categoria, Plato, Restaurante


@admin.register(Restaurante)
class RestauranteAdmin(admin.ModelAdmin):
    list_display = ["nombre_fantasia", "abierto_ahora"]

    def has_add_permission(self, request):
        # Solo se permite un registro de configuración.
        return not Restaurante.objects.exists()


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nombre", "icono", "orden", "activa"]
    list_editable = ["orden", "activa"]


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ["codigo", "nombre", "categoria", "precio", "disponible", "es_vegano"]
    list_filter = ["categoria", "disponible", "es_vegano"]
    search_fields = ["codigo", "nombre"]
