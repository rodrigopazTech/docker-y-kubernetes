# Curso Práctico de Docker y Kubernetes

Repositorio oficial del curso introductorio-práctico de **Docker y Kubernetes** orientado a desarrolladores que despliegan aplicaciones reales (16 sesiones de 1 hora).

## Metodología

Cada clase sigue un flujo visual y práctico:

1. **Diagrama conceptual (15 min):** entendemos la arquitectura y el problema que resuelve cada pieza.
2. **Práctica en vivo (35 min):** escribimos archivos declarativos (`Dockerfile`, `compose.yaml`, manifiestos YAML de Kubernetes) y ejecutamos comandos reales en terminal.
3. **Cierre y reto semanal (10 min):** verificación rápida y ejercicio corto para reforzar lo aprendido.

## Estructura del repositorio

```text
docker_y_kubernets/
├── README.md        # Esta guía
├── temario.md       # Mapa completo de los 4 módulos y 16 clases
├── app/             # Aplicación evolutiva (API FastAPI + Micro-Frontend HTML/JS)
│   ├── api/         # Backend en Python con FastAPI y PostgreSQL
│   └── web/         # Interfaz ligera en HTML + JavaScript puro
└── clases/          # Material publicado después de cada sesión en vivo
```

## Requisitos previos

- **Docker Desktop** instalado y en ejecución ([guía oficial](https://docs.docker.com/get-started/get-docker/)).
- Terminal moderna:
  - **macOS / Linux:** Terminal integrada o iTerm2.
  - **Windows:** PowerShell o Windows Terminal (evitar Git Bash para sesiones interactivas `exec -it`).
- Editor de código (VS Code o similar) y **Git** para actualizar el repositorio cada semana con `git pull`.

## Mapa del curso

Consulta el detalle de módulos, prácticas y referencias oficiales en [temario.md](./temario.md).
