from rest_framework import generics, viewsets
from rest_framework.exceptions import NotFound
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly

from .models import Categoria, Plato, Restaurante
from .serializers import CategoriaSerializer, PlatoSerializer, RestauranteSerializer


class RestauranteView(generics.RetrieveAPIView):
    """GET /api/restaurante/ -> un objeto JSON (no un array)."""

    serializer_class = RestauranteSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        restaurante = Restaurante.objects.first()
        if restaurante is None:
            raise NotFound("El restaurante aún no está configurado.")
        return restaurante


class CategoriaListView(generics.ListAPIView):
    """GET /api/categorias/ -> solo categorías activas."""

    queryset = Categoria.objects.filter(activa=True)
    serializer_class = CategoriaSerializer
    permission_classes = [AllowAny]


class PlatoViewSet(viewsets.ModelViewSet):
    """CRUD de platos: leer es público, escribir exige JWT."""

    queryset = Plato.objects.select_related("categoria")
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
