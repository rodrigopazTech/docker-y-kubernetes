"""
API de Tareas — Aplicación evolutiva del Curso Práctico de Docker y Kubernetes.

Esta misma aplicación acompaña todo el curso:
- Clases 3 y 6:  Empaquetado en Dockerfile, optimización y buenas prácticas (GET /).
- Clases 4 y 5:  Redes, volúmenes y Docker Compose con PostgreSQL (/tasks).
- Clases 10-11:  Deployments, Rolling Updates (`version`) y Services (`servidor_o_pod`).
- Clase 12:      ConfigMaps (`APP_MESSAGE`, `DB_HOST`) y Secrets (`DB_PASS`).
- Clase 13:      Persistencia en Kubernetes con PersistentVolumeClaim (tabla `tasks`).
- Clase 15:      Liveness (`/health/live`) vs. Readiness (`/health/ready`) Probes.
"""

from contextlib import asynccontextmanager
import os
import socket

from fastapi import FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
import psycopg
from pydantic import BaseModel, Field

# ==============================================================================
# 1. CONFIGURACIÓN POR VARIABLES DE ENTORNO (12-Factor App)
# ------------------------------------------------------------------------------
# QUÉ:   Lee la configuración y credenciales desde variables de entorno del SO.
# CÓMO:  `os.getenv("CLAVE", "valor_por_defecto")` permite inyectar valores en
#        tiempo de ejecución (`docker run -e`, `.env`, ConfigMap o Secret).
# POR QUÉ: Nunca debemos quemar contraseñas ni hosts en el código ni reconstruir
#          la imagen Docker cada vez que cambiamos de entorno (dev/staging/prod).
# ==============================================================================
APP_MESSAGE = os.getenv("APP_MESSAGE", "Hola desde mi contenedor")
APP_VERSION = os.getenv("APP_VERSION", "v1")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "tareas_db")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASS", "secreto123")


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)


# ==============================================================================
# 2. CONEXIÓN RESILIENTE A POSTGRESQL (Psycopg 3)
# ------------------------------------------------------------------------------
# QUÉ:   Crea conexiones cortas a PostgreSQL con timeout explícito y asegura que
#        la tabla `tasks` exista sin necesidad de migraciones manuales en clase.
# CÓMO:  Usamos `psycopg.connect(..., connect_timeout=2)` junto con bloques `with`
#        para garantizar que cada conexión y cursor se cierren automáticamente.
# POR QUÉ: En contenedores y Kubernetes, la API puede arrancar antes que la base
#          de datos o correr sin ella (Clase 3). Un timeout corto evita bloqueos
#          eternos y permite que `readinessProbe` responda rápido si cae la BD.
# ==============================================================================
def get_db_connection() -> psycopg.Connection:
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        connect_timeout=2,
    )


def ensure_tasks_table(conn: psycopg.Connection) -> None:
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title TEXT NOT NULL
            );
            """
        )
    conn.commit()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Intenta inicializar la tabla al arrancar sin tumbar la API si no hay BD."""
    try:
        with get_db_connection() as conn:
            ensure_tasks_table(conn)
    except psycopg.Error:
        # En la Clase 3 (solo contenedor API) aún no existe PostgreSQL;
        # la API debe arrancar normalmente para responder GET / y /health/live.
        pass
    yield


app = FastAPI(
    title="API de Tareas — Curso Docker & Kubernetes",
    version=APP_VERSION,
    lifespan=lifespan,
)

# ==============================================================================
# 3. CORS PARA EL MICRO-FRONTEND (`app/web`)
# ------------------------------------------------------------------------------
# QUÉ:   Autoriza peticiones HTTP desde el navegador cuando el frontend corre en
#        otro puerto (ej. localhost:8080 llamando a localhost:8000).
# CÓMO:  `CORSMiddleware` lee los orígenes permitidos desde `CORS_ORIGINS`.
# POR QUÉ: Sin CORS el navegador bloquearía las llamadas `fetch()` del frontend
#          en Docker Compose antes de introducir un reverse proxy / Ingress.
# ==============================================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in CORS_ORIGINS],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==============================================================================
# 4. IDENTIDAD DEL CONTENEDOR / POD
# ------------------------------------------------------------------------------
# QUÉ:   Devuelve el mensaje configurado, la versión y el hostname del contenedor.
# CÓMO:  `socket.gethostname()` devuelve el ID del contenedor en Docker o el
#        nombre del Pod en Kubernetes (ej. `api-deployment-7c9f8b-x2k9p`).
# POR QUÉ: Permite verificar visualmente el balanceo de carga entre réplicas
#          (Clase 11) y los Rolling Updates al cambiar `APP_VERSION` (Clase 10).
# ==============================================================================
@app.get("/")
def read_root():
    return {
        "mensaje": APP_MESSAGE,
        "version": APP_VERSION,
        "servidor_o_pod": socket.gethostname(),
    }


# ==============================================================================
# 5. ENDPOINTS DE SALUD: LIVENESS vs. READINESS (Clase 15)
# ------------------------------------------------------------------------------
# QUÉ:   Separa la salud del proceso (`/health/live`) de la disponibilidad para
#        recibir tráfico real con base de datos (`/health/ready`).
# CÓMO:  `/health/live` responde 200 mientras Python/Uvicorn siga respondiendo.
#        `/health/ready` ejecuta `SELECT 1` en PostgreSQL y devuelve 503 si falla.
# POR QUÉ: Si la BD se cae, Kubernetes NO debe reiniciar infinitamente el Pod de
#          la API (liveness sigue sano); solo debe sacarlo del Service (readiness
#          falla) hasta que la base de datos vuelva a responder.
# ==============================================================================
@app.get("/health")
@app.get("/health/live")
def liveness_probe():
    return {
        "status": "alive",
        "servidor_o_pod": socket.gethostname(),
    }


@app.get("/health/ready")
def readiness_probe(response: Response):
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
        return {
            "status": "ready",
            "database": "connected",
            "servidor_o_pod": socket.gethostname(),
        }
    except psycopg.Error as exc:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {
            "status": "not_ready",
            "database": "unreachable",
            "detail": str(exc),
        }


# ==============================================================================
# 6. CRUD MÍNIMO DE TAREAS EN POSTGRESQL (Clases 4, 5, 13 y 16)
# ------------------------------------------------------------------------------
# QUÉ:   Permite listar, crear y borrar tareas persistidas en PostgreSQL.
# CÓMO:  Consultas parametrizadas (`%s`) con `psycopg` dentro de un único bloque
#        `with get_db_connection() as conn:` por petición.
# POR QUÉ: Sirve para demostrar persistencia real: cuando destruimos el contenedor
#          o Pod de PostgreSQL, las tareas sobreviven solo si hay un Volumen/PVC.
# ==============================================================================
@app.get("/tasks")
def list_tasks():
    try:
        with get_db_connection() as conn:
            ensure_tasks_table(conn)
            with conn.cursor() as cur:
                cur.execute("SELECT id, title FROM tasks ORDER BY id DESC;")
                rows = cur.fetchall()
        return [{"id": row[0], "title": row[1]} for row in rows]
    except psycopg.Error as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Error al conectar con PostgreSQL: {exc}",
        ) from exc


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    try:
        with get_db_connection() as conn:
            ensure_tasks_table(conn)
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO tasks (title) VALUES (%s) RETURNING id;",
                    (task.title.strip(),),
                )
                task_id = cur.fetchone()[0]
            conn.commit()
        return {"id": task_id, "title": task.title.strip()}
    except psycopg.Error as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Error al guardar en PostgreSQL: {exc}",
        ) from exc


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    try:
        with get_db_connection() as conn:
            ensure_tasks_table(conn)
            with conn.cursor() as cur:
                cur.execute("DELETE FROM tasks WHERE id = %s RETURNING id;", (task_id,))
                deleted = cur.fetchone()
            conn.commit()
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarea {task_id} no encontrada",
            )
    except psycopg.Error as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Error al eliminar en PostgreSQL: {exc}",
        ) from exc
