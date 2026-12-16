from django.core.management.base import BaseCommand

from carta.models import Categoria, Plato, Restaurante


class Command(BaseCommand):
    help = "Carga datos de ejemplo (se puede ejecutar varias veces sin duplicar)."

    def handle(self, *args, **options):
        if not Restaurante.objects.exists():
            Restaurante.objects.create(
                nombre_fantasia="Fudo Bistro & Taproom",
                direccion="Av. Providencia 1420, Santiago",
                telefono_reservas="+56 9 8765 4321",
                horario_atencion="Lun - Sáb: 12:30 a 23:30 hrs",
                abierto_ahora=True,
            )

        categorias = {}
        for orden, (nombre, icono) in enumerate(
            [("Burgers Artesanales", "🍔"), ("Coctelería de Autor", "🍸")], start=1
        ):
            categorias[nombre], _ = Categoria.objects.get_or_create(
                nombre=nombre, defaults={"icono": icono, "orden": orden}
            )

        platos = [
            ("PLT-SMASH-01", "Doble Bacon Smash Burger",
             "Doble medallón de 110g, queso cheddar, tocino ahumado y salsa Fudo en pan brioche.",
             8990, "Burgers Artesanales", False),
            ("PLT-VEG-01", "Burger Vegana de Garbanzos",
             "Medallón de garbanzos, palta, tomate y veganesa en pan integral.",
             7990, "Burgers Artesanales", True),
            ("BEB-SOUR-01", "Pisco Sour de la Casa",
             "Pisco chileno, limón de pica y jarabe de goma.",
             4990, "Coctelería de Autor", False),
        ]
        for codigo, nombre, descripcion, precio, categoria, vegano in platos:
            Plato.objects.get_or_create(
                codigo=codigo,
                defaults={
                    "nombre": nombre,
                    "descripcion": descripcion,
                    "precio": precio,
                    "categoria": categorias[categoria],
                    "es_vegano": vegano,
                },
            )

        self.stdout.write(self.style.SUCCESS("Datos de ejemplo cargados."))
