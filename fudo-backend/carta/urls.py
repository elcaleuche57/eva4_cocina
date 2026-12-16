from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CategoriaListView, PlatoViewSet, RestauranteView

router = DefaultRouter()
router.register("platos", PlatoViewSet, basename="plato")

urlpatterns = [
    path("restaurante/", RestauranteView.as_view(), name="restaurante"),
    path("categorias/", CategoriaListView.as_view(), name="categorias"),
    path("", include(router.urls)),
]
