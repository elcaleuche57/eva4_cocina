# Fudo REST - Back-End (Django + DRF)

API para el Front-End https://github.com/ematias10/fudo-frontend-vite (TI3041).
Requiere Python 3.10 o superior.

## Puesta en marcha

Windows (PowerShell):

    python -m venv venv
    venv\Scripts\activate

Linux / macOS:

    python3 -m venv venv
    source venv/bin/activate

Luego, en ambos casos:

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py cargar_datos
    python manage.py createsuperuser
    python manage.py runserver

Si PowerShell bloquea la activación, usa la consola CMD.

En otra terminal, dentro del Front-End (sin modificarlo):

    npm install
    npm run dev

- Carta: http://localhost:5173 (en "Acceso Cocina" usa el superusuario que creaste)
- Administrador: http://127.0.0.1:8000/admin/ (logo, abierto/cerrado, categorías, fotos)

## Pruebas

    python manage.py test carta

## Endpoints

| Método | Ruta | Acceso | Éxito |
|---|---|---|---|
| GET | /api/restaurante/ | Público | 200 (objeto) |
| GET | /api/categorias/ | Público | 200 (solo activas) |
| GET | /api/platos/ | Público | 200 |
| POST | /api/platos/ | JWT | 201 |
| PATCH | /api/platos/<id>/ | JWT | 200 |
| DELETE | /api/platos/<id>/ | JWT | 204 |
| POST | /api/token/ | Usuario y clave | 200 |
| POST | /api/token/refresh/ | Refresh token | 200 |

## Estructura y decisiones (para la defensa)

- `carta/models.py`: `Restaurante` es independiente; `Categoria` (padre) y `Plato`
  (hijo) se relacionan con una ForeignKey. `PROTECT` impide borrar una categoría con platos.
- `carta/serializers.py`: convierten modelos a JSON y validan la entrada.
  `categoria_nombre` usa `source="categoria.nombre"`.
- `carta/views.py`: vistas genéricas para lo que es solo lectura y `ModelViewSet`
  para el CRUD de platos. `IsAuthenticatedOrReadOnly`: leer es libre, escribir exige token.
- `select_related("categoria")`: evita una consulta extra por cada plato.
- `COERCE_DECIMAL_TO_STRING = False`: el precio sale como número, como pide el contrato.
- CORS: el navegador bloquea llamadas entre puertos distintos (5173 y 8000) si no se autorizan.
- JWT: el login entrega un token `access` (dura 5 minutos por defecto) y un `refresh`
  (1 día). Cuando el primero vence, el Front-End lo renueva solo.

La configuración (DEBUG, SECRET_KEY, SQLite) es para desarrollo, no para producción.
