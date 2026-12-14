# Aplicación Evolutiva del Curso (`app/`)

Esta carpeta contiene el proyecto base que acompañará las 16 clases del curso:

- **`api/`**: Backend ligero en **Python (FastAPI)** gestionado con **`uv`** (`pyproject.toml` + `uv.lock`) y conectado a **PostgreSQL** (`psycopg` v3).
  - `GET /`: devuelve `mensaje`, `version` y `servidor_o_pod` (clave para ver balanceo de carga y Rolling Updates).
  - `GET /health/live` y `GET /health/ready`: endpoints separados para demostrar *Liveness* vs. *Readiness Probes*.
  - `GET /tasks`, `POST /tasks`, `DELETE /tasks/{id}`: CRUD mínimo para comprobar persistencia en volúmenes y PVC.
  - `GET /docs`: documentación interactiva Swagger incluida automáticamente.
  - Ejecución local opcional con `uv`: `cd app/api && uv run uvicorn main:app --reload`
- **`web/`**: Micro-frontend en **HTML + CSS + JavaScript puro** (sin dependencias externas) para servir con **Nginx** y visualizar en vivo el hostname del Pod, los probes y las tareas guardadas.

> En las **Clases 1 y 2** aún no tocamos esta carpeta (trabajamos con imágenes oficiales como `hello-world` y `nginx`). A partir de la **Clase 3** empezaremos a empaquetar y desplegar esta aplicación paso a paso.
