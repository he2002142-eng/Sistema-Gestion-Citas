# Sistema de Gestión de Citas – API REST

API REST desarrollada con Python, FastAPI y SQLite para administrar citas de cualquier tipo de servicio: asesorías, reuniones, consultas, trámites y servicios personales.

## Requisitos

- Python 3.10 o superior
- pip

## Instalación en Windows

1. Descomprime el proyecto.
2. Abre una terminal dentro de la carpeta `Sistema_Gestion_Citas`.
3. (Opcional, recomendado) Crea un entorno virtual:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Instala las dependencias:

```bash
pip install -r requirements.txt
```

5. Inicia el servidor:

```bash
uvicorn main:app --reload
```

6. Abre la documentación interactiva:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/openapi.json

La base de datos `citas.db` se crea automáticamente al iniciar la API.

## Endpoints

| Método | Ruta | Descripción | Respuesta principal |
|---|---|---|---|
| GET | `/citas` | Lista todas las citas | 200 |
| GET | `/citas/{cita_id}` | Consulta una cita por ID | 200, 404 |
| POST | `/citas` | Registra una cita | 201, 400 |
| PUT | `/citas/{cita_id}` | Actualiza una cita | 200, 400, 404 |
| DELETE | `/citas/{cita_id}` | Elimina una cita | 200, 404 |

También se manejan errores internos 500. Los datos faltantes o inválidos generan 400; el endpoint de actualización también devuelve 400 si no se envía ningún campo.

## Ejemplo para POST /citas

```json
{
  "nombre_cliente": "Juan Pérez",
  "telefono": "9991234567",
  "correo": "juan@email.com",
  "servicio": "Asesoría",
  "fecha": "2026-12-10",
  "hora": "10:30:00",
  "descripcion": "Primera sesión de asesoría"
}
```

## Ejemplo para PUT /citas/1

Se pueden enviar únicamente los campos que se desean modificar:

```json
{
  "servicio": "Asesoría de seguimiento",
  "hora": "11:00:00"
}
```

## Pruebas rápidas con Swagger

1. Entra a `/docs`.
2. Abre `POST /citas`, pulsa **Try it out**, pega el JSON de ejemplo y pulsa **Execute**.
3. Comprueba que la respuesta sea 201.
4. Prueba `GET /citas` para consultar el registro.
5. Prueba `GET /citas/1` para consultar una cita individual.
6. Prueba `PUT /citas/1` para modificarla.
7. Prueba `DELETE /citas/1` para eliminarla.
8. Prueba un ID inexistente para observar el código 404.

## Publicación en Render

1. Crea una cuenta en https://render.com/.
2. Sube esta carpeta a un repositorio de GitHub.
3. En Render selecciona **New +** y después **Blueprint** (o crea un Web Service).
4. Conecta el repositorio que contiene `render.yaml`.
5. Render instalará las dependencias y ejecutará el comando de inicio.
6. Al finalizar, copia la URL pública que Render asigne.
7. Comprueba `https://TU-URL.onrender.com/docs`.

**Importante sobre el plan gratuito:** el sistema utiliza SQLite y el almacenamiento local de una instancia gratuita de Render puede ser efímero. Los datos pueden perderse cuando la instancia se reinicia o se vuelve a desplegar. Para conservar datos de forma permanente, configura una base de datos PostgreSQL administrada y adapta la conexión, o utiliza almacenamiento persistente compatible con tu plan.

## Códigos HTTP contemplados

- **200 OK:** consulta, actualización o eliminación exitosa.
- **201 Created:** cita registrada.
- **400 Bad Request:** solicitud de actualización sin campos.
- **404 Not Found:** cita inexistente.
- **500 Internal Server Error:** error interno no esperado o de base de datos.
- **400 Bad Request:** FastAPI detecta datos faltantes o inválidos.

## Objetivo del proyecto

Desarrollar una API REST que implemente operaciones CRUD, utilice correctamente los verbos HTTP, valide los datos recibidos, documente sus endpoints mediante OpenAPI 3.0 / Swagger y pueda desplegarse en un servicio de alojamiento en la nube.
