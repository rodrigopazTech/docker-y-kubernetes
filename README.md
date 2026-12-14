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
├── INSTALACION.md   # Guía paso a paso de instalación (Windows, macOS y Linux)
├── temario.md       # Mapa completo de los 4 módulos y 16 clases
├── app/             # Aplicación evolutiva (API FastAPI + Micro-Frontend HTML/JS)
│   ├── api/         # Backend en Python con FastAPI y PostgreSQL
│   └── web/         # Interfaz ligera en HTML + JavaScript puro
└── clases/          # Material publicado después de cada sesión en vivo
```

## Requisitos previos

Antes de la **Clase 1**, sigue la guía completa en **[INSTALACION.md](./INSTALACION.md)** para dejar listo:

- **Docker Desktop** instalado y en ejecución ([guía oficial](https://docs.docker.com/get-started/get-docker/)).
- Terminal moderna (**PowerShell / Windows Terminal** en Windows; Terminal nativa en macOS/Linux).
- **Git** y editor de código (VS Code o similar) para actualizar el repositorio cada semana con `git pull`.

## Cómo descargar y actualizar el curso

```bash
# Clonar el repositorio por primera vez
git clone <URL_DEL_REPOSITORIO>
cd docker_y_kubernets

# Cada semana, después de clase, actualiza el material con:
git pull origin main
```

*(Si aún no tienes Git, puedes descargarlo desde el botón verde **`<> Code` → `Download ZIP`** en GitHub).*

## Mapa del curso

Consulta el detalle de módulos, prácticas y referencias oficiales en [temario.md](./temario.md).
