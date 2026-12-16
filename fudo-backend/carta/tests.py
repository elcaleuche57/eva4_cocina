import io
import shutil
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from PIL import Image
from rest_framework.test import APITestCase

from .models import Categoria, Plato, Restaurante

MEDIA_TEMPORAL = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=MEDIA_TEMPORAL)
class ContratoApiTests(APITestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(MEDIA_TEMPORAL, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        User.objects.create_user("cocina", password="clave-de-prueba")
        Restaurante.objects.create(
            nombre_fantasia="Fudo", direccion="Calle 1",
            telefono_reservas="123", horario_atencion="12 a 23",
        )
        self.categoria = Categoria.objects.create(nombre="Burgers", orden=1)
        Categoria.objects.create(nombre="Oculta", activa=False)
        self.plato = Plato.objects.create(
            codigo="P1", nombre="Smash", descripcion="x",
            precio=8990, categoria=self.categoria,
        )

    def login(self):
        r = self.client.post(
            "/api/token/", {"username": "cocina", "password": "clave-de-prueba"}
        )
        self.assertEqual(r.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {r.data['access']}")
        return r.data

    def datos_plato(self, **extra):
        return {
            "codigo": "P2", "nombre": "Nuevo", "descripcion": "y", "precio": 5000,
            "categoria": self.categoria.id, "disponible": True, "es_vegano": False,
            **extra,
        }

    def test_restaurante_es_un_objeto_publico(self):
        r = self.client.get("/api/restaurante/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["nombre_fantasia"], "Fudo")

    def test_categorias_solo_activas(self):
        r = self.client.get("/api/categorias/")
        self.assertEqual([c["nombre"] for c in r.json()], ["Burgers"])

    def test_platos_publicos_con_precio_numerico(self):
        plato = self.client.get("/api/platos/").json()[0]
        self.assertEqual(plato["precio"], 8990)
        self.assertNotIsInstance(plato["precio"], str)
        self.assertEqual(plato["categoria_nombre"], "Burgers")

    def test_escritura_sin_token_responde_401(self):
        url = f"/api/platos/{self.plato.id}/"
        self.assertEqual(self.client.post("/api/platos/", self.datos_plato()).status_code, 401)
        self.assertEqual(self.client.patch(url, {"disponible": False}).status_code, 401)
        self.assertEqual(self.client.delete(url).status_code, 401)

    def test_refresh_entrega_nuevo_access(self):
        tokens = self.login()
        r = self.client.post("/api/token/refresh/", {"refresh": tokens["refresh"]})
        self.assertEqual(r.status_code, 200)
        self.assertIn("access", r.data)

    def test_patch_disponibilidad(self):
        self.login()
        r = self.client.patch(
            f"/api/platos/{self.plato.id}/", {"disponible": False}, format="json"
        )
        self.assertEqual(r.status_code, 200)
        self.assertFalse(r.json()["disponible"])

    def test_crear_con_json(self):
        self.login()
        r = self.client.post("/api/platos/", self.datos_plato(), format="json")
        self.assertEqual(r.status_code, 201)

    def test_crear_con_imagen(self):
        self.login()
        buffer = io.BytesIO()
        Image.new("RGB", (10, 10), "red").save(buffer, "PNG")
        imagen = SimpleUploadedFile("foto.png", buffer.getvalue(), "image/png")
        r = self.client.post(
            "/api/platos/", self.datos_plato(imagen=imagen), format="multipart"
        )
        self.assertEqual(r.status_code, 201)
        self.assertIn("/media/platos/", r.json()["imagen"])

    def test_codigo_repetido_responde_400(self):
        self.login()
        r = self.client.post("/api/platos/", self.datos_plato(codigo="P1"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_eliminar(self):
        self.login()
        r = self.client.delete(f"/api/platos/{self.plato.id}/")
        self.assertEqual(r.status_code, 204)
        self.assertFalse(Plato.objects.exists())
