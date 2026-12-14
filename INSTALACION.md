# Guía de Instalación y Preparación del Entorno

Esta guía cubre todo lo que necesitas tener instalado y verificado antes de la **Clase 1** (y durante todo el curso de Docker y Kubernetes).

- **Página oficial de descarga:** [Get Docker — docs.docker.com](https://docs.docker.com/get-started/get-docker/)

---

## 1. Qué necesitas instalar (y qué NO todavía)

### Obligatorio desde la Clase 1
1. **Docker Desktop** (o Docker Engine en Linux).
2. **Terminal moderna:**
   - **Windows:** PowerShell o Windows Terminal *(evita CMD antiguo o Git Bash para comandos interactivos `exec -it`)*.
   - **macOS / Linux:** Terminal del sistema o iTerm2.
3. **Navegador web** (Chrome, Edge, Firefox o Safari) para probar los contenedores en `localhost`.

### Recomendable (pero no bloquea la Clase 1)
- **Git** (para clonar este repositorio y traer el material nuevo cada semana con `git pull`).
- **VS Code** o tu editor de código preferido.

### Lo que NO necesitas instalar para empezar
- No necesitas instalar Python, `uv`, PostgreSQL, Postman ni Minikube aparte. Más adelante (Clase 8) activaremos **Kubernetes** con un solo clic dentro del mismo Docker Desktop.
- **No necesitas crear cuenta en Docker Hub para la Clase 1.** En la pantalla inicial de Docker Desktop puedes elegir *"Skip"* / *"Continue without signing in"*.

---

## 2. Instalación paso a paso por Sistema Operativo

### Windows (10 / 11 de 64 bits)

Guía oficial: [Install Docker Desktop on Windows](https://docs.docker.com/desktop/setup/install/windows-install/)

1. **Activar WSL 2 (Windows Subsystem for Linux):**
   Abre **PowerShell como Administrador** y ejecuta:
   ```powershell
   wsl --install
   ```
   *(Si ya tienes WSL instalado, ejecuta `wsl --update` para asegurarte de estar en la versión 2).*
2. **Reinicia tu computadora** si Windows te lo solicita.
3. Descarga **Docker Desktop for Windows (AMD64 / ARM64 según tu equipo)** desde [docs.docker.com/get-started/get-docker/](https://docs.docker.com/get-started/get-docker/).
4. Ejecuta el instalador dejando marcada la opción **"Use WSL 2 instead of Hyper-V"** (recomendado).
5. Abre **Docker Desktop**, acepta los términos, salta el inicio de sesión (*Skip*) y espera a que la barra inferior muestre **Engine running** (ícono verde).

---

### macOS

Guía oficial: [Install Docker Desktop on Mac](https://docs.docker.com/desktop/setup/install/mac-install/)

1. **Verifica qué procesador tiene tu Mac** antes de descargar:
   Menú de la manzana () → **Acerca de este Mac** → revisa el campo **Chip / Procesador**:
   - **Apple M1 / M2 / M3 / M4** → descarga **Docker Desktop for Mac with Apple silicon**.
   - **Intel** → descarga **Docker Desktop for Mac with Intel chip**.
2. Abre el archivo `Docker.dmg` y arrastra el ícono de **Docker** hacia la carpeta **Applications**.
3. Abre **Docker** desde Aplicaciones, concede permisos si macOS lo solicita, salta el inicio de sesión (*Skip*) y espera a que aparezca **Engine running**.

---

### Linux (Ubuntu / Debian / Fedora)

Guía oficial: [Install Docker Engine on Linux](https://docs.docker.com/engine/install/)

1. Sigue la instalación oficial para tu distribución (incluye el paquete `docker-compose-plugin`).
2. Permite ejecutar `docker` sin escribir `sudo` en cada comando:
   ```bash
   sudo usermod -aG docker "$USER"
   ```
3. **Cierra sesión y vuelve a entrar** (o reinicia) para que el cambio de grupo tome efecto.
4. Verifica que el servicio esté activo:
   ```bash
   sudo systemctl enable --now docker
   ```

---

## 3. Verificación rápida (2 minutos antes de clase)

Abre tu terminal y ejecuta estos 3 comandos en orden:

```bash
# 1. Confirmar que la CLI de Docker está instalada
docker --version

# 2. Confirmar que el motor (Docker Engine / Daemon) está corriendo
docker info --format '{{.ServerVersion}} | {{.OperatingSystem}}'

# 3. Ejecutar un contenedor de prueba mínimo y borrarlo al terminar
docker run --rm hello-world
```

**Criterio de éxito:**
- `docker --version` imprime un número de versión (ej. `Docker version 29.x.x`).
- `docker info` responde sin errores.
- `docker run --rm hello-world` imprime **`Hello from Docker!`**.

---

## 4. Clonar o descargar el repositorio del curso

### Opción A: Con Git (recomendado)

Abre tu terminal en la carpeta donde guardas tus proyectos y ejecuta:

```bash
# 1. Clonar el repositorio (rama pública `main`)
git clone <URL_DEL_REPOSITORIO>

# 2. Entrar a la carpeta del curso
cd docker_y_kubernets
```

Al finalizar cada clase semanal, solo ejecuta este comando dentro de la carpeta del curso para recibir el material, los diagramas y los ejercicios nuevos:

```bash
git pull origin main
```

### Opción B: Sin Git (descarga rápida en ZIP)

Si todavía no tienes Git instalado para la Clase 1:

1. Abre el enlace del repositorio en tu navegador: `<URL_DEL_REPOSITORIO>`
2. Haz clic en el botón verde **`<> Code`** → **`Download ZIP`**.
3. Descomprime la carpeta en tu computadora y ábrela con tu editor o terminal.

---

## 5. Solución rápida a los errores más comunes

| Error | Causa | Cómo resolverlo |
| --- | --- | --- |
| `Cannot connect to the Docker daemon` | Docker Desktop está cerrado o aún está arrancando. | Abre Docker Desktop y espera a que el estado cambie a **Engine running**. |
| `WSL 2 installation is incomplete` (Windows) | Falta actualizar el kernel de WSL 2 o reiniciar. | Abre PowerShell como Administrador, ejecuta `wsl --update`, reinicia Windows y vuelve a abrir Docker Desktop. |
| `Hardware assisted virtualization...` (Windows) | La virtualización está desactivada en la BIOS/UEFI. | Habilita **Intel VT-x** o **AMD-V / SVM** en la configuración de BIOS de tu equipo. |
| `Bad CPU type in executable` (macOS) | Descargaste el instalador de Intel en un Mac Apple Silicon (o viceversa). | Desinstala Docker Desktop y descarga el instalador correcto para tu chip. |
| `permission denied while trying to connect to the Docker daemon socket` (Linux) | Tu usuario aún no pertenece al grupo `docker`. | Ejecuta `sudo usermod -aG docker "$USER"` y reinicia tu sesión de usuario. |
