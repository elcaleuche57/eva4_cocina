from rest_framework import serializers

from .models import Categoria, Plato, Restaurante


class RestauranteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurante
        fields = "__all__"


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = "__all__"
        extra_kwargs = {
            "nombre": {
                "error_messages": {
                    "required": "El nombre es obligatorio.",
                    "blank": "El nombre no puede estar vacío.",
                    "null": "El nombre es obligatorio.",
                }
            }
        }

    def validate_nombre(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )

        repetidas = Categoria.objects.filter(nombre__iexact=value)
        if self.instance:
            # Al editar, no se compara consigo misma
            repetidas = repetidas.exclude(pk=self.instance.pk)
        if repetidas.exists():
            raise serializers.ValidationError("Ya existe una categoría con ese nombre.")

        return value


class PlatoSerializer(serializers.ModelSerializer):
    categoria = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(),
        error_messages={
            "required": "La categoría es obligatoria.",
            "null": "La categoría es obligatoria.",
            "does_not_exist": "La categoría indicada no existe.",
            "incorrect_type": "La categoría debe ser un ID válido.",
        },
    )

    class Meta:
        model = Plato
        fields = "__all__"

    def validate_precio(self, value):
        if value is None or value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0.")
        return value