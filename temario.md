# Temario — Curso Práctico de Docker y Kubernetes (16 clases)

Curso práctico de **16 sesiones (1 hora semanal)** enfocado en el perfil de desarrollador que construye, empaqueta y despliega aplicaciones reales usando una sola aplicación evolutiva (`app/api` en FastAPI + `app/web` en HTML/JS + PostgreSQL).

---

## Módulo 1: Fundamentos de Docker (Clases 1–4)

| Clase | Carpeta | Tema | Diagrama clave | Práctica en vivo | Referencia oficial |
| --- | --- | --- | --- | --- | --- |
| **1** | `clases/modulo-01-fundamentos-docker/01-contenedores-vs-vms` | **Contenedores vs. Máquinas Virtuales** | VMs (Hypervisor + Guest OS) vs. Contenedores (Docker Engine + Kernel compartido) e Imagen vs. Contenedor. | Verificar Docker Desktop, ejecutar `hello-world` y levantar un servidor web Nginx accesible desde el navegador. | [Docker Overview](https://docs.docker.com/get-started/docker-overview/) |
| **2** | `clases/modulo-01-fundamentos-docker/02-ciclo-vida-cli` | **Ciclo de vida y CLI esencial** | Estados de un contenedor (`Created`, `Running`, `Paused`, `Stopped`, `Deleted`) y comandos que los conectan. | Dominar `run`, `ps`/`ps -a`, `logs -f`, `exec -it`, `stop`, `start`, `rm` e inspección de imágenes. | [Docker CLI Reference](https://docs.docker.com/reference/cli/docker/) |
| **3** | `clases/modulo-01-fundamentos-docker/03-dockerfile-imagenes` | **Creando tus propias imágenes (`Dockerfile`)** | Capas (*layers*) inmutables, caché de construcción y capa escribible del contenedor. | Escribir un `Dockerfile` (`FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `CMD`) para `app/api` y probar `/docs`. | [Dockerfile Reference](https://docs.docker.com/reference/dockerfile/) |
| **4** | `clases/modulo-01-fundamentos-docker/04-persistencia-redes` | **Persistencia y Redes** | Qué pasa con los datos al eliminar un contenedor; volúmenes nombrados, *bind mounts* y red *bridge* definida por el usuario. | Conectar `app/api` con PostgreSQL en una red `bridge` con volumen persistente y probar `/tasks`. | [Storage](https://docs.docker.com/engine/storage/) y [Networking](https://docs.docker.com/engine/network/) |

---

## Módulo 2: Docker en el mundo real (Clases 5–7)

| Clase | Carpeta | Tema | Diagrama clave | Práctica en vivo | Referencia oficial |
| --- | --- | --- | --- | --- | --- |
| **5** | `clases/modulo-02-docker-mundo-real/05-docker-compose` | **Multi-contenedor con Docker Compose** | Arquitectura `web` + `api` + `db` comunicándose por DNS interno y `healthcheck`. | Escribir `compose.yaml` (estándar vigente) con `api`, `web` y PostgreSQL, y levantar todo con `docker compose up --build -d`. | [Docker Compose Overview](https://docs.docker.com/compose/) |
| **6** | `clases/modulo-02-docker-mundo-real/06-optimizacion-buenas-practicas` | **Buenas prácticas y optimización** | Imagen pesada como `root` vs. imagen ligera con *Multi-stage build* y usuario no-root. | Aplicar `.dockerignore`, variables `.env`, `USER` no-root y *multi-stage build* comparando tamaños con `docker images`. | [Building Best Practices](https://docs.docker.com/build/building/best-practices/) |
| **7** | `clases/modulo-02-docker-mundo-real/07-registries-salto-k8s` | **Registries y el salto a Kubernetes** | Flujo Local → Docker Hub → Servidor; por qué Compose se queda corto en alta disponibilidad. | Etiquetar (`docker tag`), subir imágenes a Docker Hub (`docker push`) y presentar los problemas que resuelve Kubernetes. | [Docker Hub Quickstart](https://docs.docker.com/docker-hub/quickstart/) |

---

## Módulo 3: Fundamentos de Kubernetes (Clases 8–12)

| Clase | Carpeta | Tema | Diagrama clave | Práctica en vivo | Referencia oficial |
| --- | --- | --- | --- | --- | --- |
| **8** | `clases/modulo-03-fundamentos-k8s/08-arquitectura-entorno-local` | **Arquitectura de K8s y entorno local** | Control Plane (`API Server`, `Scheduler`, `Controller Manager`, `etcd`) vs. Worker Node (`Kubelet`, `kube-proxy`, runtime). | Activar Kubernetes en Docker Desktop y validar con `kubectl cluster-info` y `kubectl get nodes`. | [Kubernetes Components](https://kubernetes.io/docs/concepts/overview/components/) |
| **9** | `clases/modulo-03-fundamentos-k8s/09-pods-manifiestos-yaml` | **Pods y Manifiestos YAML** | Relación Nodo → Pod → Contenedor(es) y flujo declarativo `kubectl apply`. | Escribir el primer `pod.yaml` de `app/api`, aplicarlo, inspeccionar con `kubectl describe` y revisar `kubectl logs`. | [Pods](https://kubernetes.io/docs/concepts/workloads/pods/) |
| **10** | `clases/modulo-03-fundamentos-k8s/10-deployments-autorecuperacion` | **Deployments y Auto-recuperación** | `Deployment` → `ReplicaSet` → `Pods` (estado deseado vs. estado actual). | Crear `deployment.yaml` con 3 réplicas, eliminar un Pod para ver *self-healing* y ejecutar un *rolling update*. | [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) |
| **11** | `clases/modulo-03-fundamentos-k8s/11-networking-services` | **Networking: Services** | IPs efímeras de Pods vs. IP/DNS estable de un `Service` (`ClusterIP` y `NodePort`). | Exponer PostgreSQL con `ClusterIP` y la API/Web con `NodePort`, observando el balanceo en `servidor_o_pod`. | [Services](https://kubernetes.io/docs/concepts/services-networking/service/) |
| **12** | `clases/modulo-03-fundamentos-k8s/12-configmaps-secrets` | **Configuración: ConfigMaps y Secrets** | Desacoplar configuración (`APP_MESSAGE`, `DB_HOST`) y credenciales (`DB_PASS`) de la imagen. | Crear un `ConfigMap` y un `Secret`, inyectarlos con `envFrom`/`valueFrom` y verificar cambios sin reconstruir la imagen. | [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/) y [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/) |

---

## Módulo 4: Producción básica y cierre (Clases 13–16)

| Clase | Carpeta | Tema | Diagrama clave | Práctica en vivo | Referencia oficial |
| --- | --- | --- | --- | --- | --- |
| **13** | `clases/modulo-04-produccion-y-cierre/13-almacenamiento-pvc` | **Almacenamiento en K8s** | Relación `Pod` → `PersistentVolumeClaim (PVC)` → `PersistentVolume (PV)`. | Desplegar PostgreSQL con `PVC`, crear tareas, destruir el Pod de BD y comprobar que los datos sobreviven. | [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) |
| **14** | `clases/modulo-04-produccion-y-cierre/14-exposicion-http-ingress` | **Exposición HTTP (Ingress / Enrutamiento)** | Un único punto de entrada HTTP enrutando `/` (`web`) y `/api` (`api`) a Services distintos. | Configurar enrutamiento HTTP unificado para el frontend (`app/web`) y la API (`app/api`) en Docker Desktop. | [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/) |
| **15** | `clases/modulo-04-produccion-y-cierre/15-salud-limites-recursos` | **Salud y límites de recursos** | `livenessProbe` (`/health/live`) vs. `readinessProbe` (`/health/ready`) y `requests`/`limits`. | Agregar probes y límites de CPU/RAM al Deployment; simular caída de BD para ver cómo cambia el estado `READY`. | [Configure Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) |
| **16** | `clases/modulo-04-produccion-y-cierre/16-proyecto-final-integrador` | **Proyecto Final Integrador** | Arquitectura completa migrada de `compose.yaml` a Kubernetes (`Web` + `API` + `PostgreSQL` + `Secrets` + `PVC` + `Probes`). | Desplegar todo el stack completo de principio a fin y revisar cómo presentar el proyecto en portafolio y CV. | [Kubernetes Tutorials](https://kubernetes.io/docs/tutorials/) |
