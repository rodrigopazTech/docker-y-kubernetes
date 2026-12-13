/* ==============================================================================
 * Micro-Frontend de Tareas (HTML + JavaScript puro, cero build obligatorio)
 * ------------------------------------------------------------------------------
 * QUÉ:   Consume la API de FastAPI para mostrar identidad del contenedor/Pod,
 *        estado de probes (Liveness/Readiness) y CRUD de tareas en PostgreSQL.
 * CÓMO:  Usa `fetch()` nativo contra una URL configurable (guardada en
 *        `localStorage` o tomada de `?api=` en la URL del navegador).
 * POR QUÉ: Permite que en las clases de Docker Compose, Services e Ingress los
 *          alumnos vean en vivo el balanceo entre réplicas (`servidor_o_pod`) y
 *          la caída/recuperación de PostgreSQL sin depender de frameworks JS.
 * ============================================================================== */

const STORAGE_KEY = "curso_docker_k8s_api_url";

function getInitialApiUrl() {
  const params = new URLSearchParams(window.location.search);
  const fromQuery = params.get("api");
  if (fromQuery) return fromQuery.replace(/\/$/, "");

  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved) return saved.replace(/\/$/, "");

  // Valor por defecto útil para Docker Compose / entorno local
  return "http://localhost:8000";
}

let apiUrl = getInitialApiUrl();

const el = {
  apiUrlInput: document.getElementById("api-url-input"),
  saveApiUrl: document.getElementById("save-api-url"),
  refreshBtn: document.getElementById("refresh-btn"),
  appMessage: document.getElementById("app-message"),
  podName: document.getElementById("pod-name"),
  appVersion: document.getElementById("app-version"),
  liveStatus: document.getElementById("live-status"),
  readyStatus: document.getElementById("ready-status"),
  taskForm: document.getElementById("task-form"),
  taskTitle: document.getElementById("task-title"),
  taskList: document.getElementById("task-list"),
  feedback: document.getElementById("feedback"),
};

el.apiUrlInput.value = apiUrl;

function setPill(node, ok, text) {
  node.textContent = text;
  node.className = `pill ${ok ? "pill-ok" : "pill-err"}`;
}

function setFeedback(message, isError = false) {
  el.feedback.textContent = message;
  el.feedback.className = isError ? "feedback error" : "feedback";
}

async function fetchRootAndHealth() {
  try {
    const res = await fetch(`${apiUrl}/`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    el.appMessage.textContent = data.mensaje;
    el.podName.textContent = data.servidor_o_pod;
    el.appVersion.textContent = `versión: ${data.version}`;
  } catch (err) {
    el.appMessage.textContent = "No se pudo conectar con la API.";
    el.podName.textContent = "sin conexión";
    el.appVersion.textContent = "versión: —";
    setFeedback(`Error de conexión hacia ${apiUrl}: ${err.message}`, true);
  }

  try {
    const res = await fetch(`${apiUrl}/health/live`);
    setPill(el.liveStatus, res.ok, res.ok ? "ALIVE (200)" : `FAIL (${res.status})`);
  } catch {
    setPill(el.liveStatus, false, "UNREACHABLE");
  }

  try {
    const res = await fetch(`${apiUrl}/health/ready`);
    setPill(
      el.readyStatus,
      res.ok,
      res.ok ? "READY + DB OK (200)" : `NOT READY (${res.status})`
    );
  } catch {
    setPill(el.readyStatus, false, "UNREACHABLE");
  }
}

async function fetchTasks() {
  try {
    const res = await fetch(`${apiUrl}/tasks`);
    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      throw new Error(errData.detail || `HTTP ${res.status}`);
    }
    const tasks = await res.json();
    renderTasks(tasks);
    setFeedback(tasks.length ? "" : "Aún no hay tareas guardadas en PostgreSQL.");
  } catch (err) {
    el.taskList.innerHTML = "";
    setFeedback(`No se pudieron cargar tareas: ${err.message}`, true);
  }
}

function renderTasks(tasks) {
  el.taskList.innerHTML = "";
  for (const task of tasks) {
    const li = document.createElement("li");
    li.className = "task-item";

    const span = document.createElement("span");
    span.textContent = `#${task.id} · ${task.title}`;

    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "btn-delete";
    btn.textContent = "Eliminar";
    btn.addEventListener("click", () => deleteTask(task.id));

    li.append(span, btn);
    el.taskList.appendChild(li);
  }
}

async function createTask(title) {
  try {
    const res = await fetch(`${apiUrl}/tasks`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });
    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      throw new Error(errData.detail || `HTTP ${res.status}`);
    }
    el.taskTitle.value = "";
    setFeedback("Tarea guardada en PostgreSQL.");
    await refreshAll();
  } catch (err) {
    setFeedback(`No se pudo crear la tarea: ${err.message}`, true);
  }
}

async function deleteTask(id) {
  try {
    const res = await fetch(`${apiUrl}/tasks/${id}`, { method: "DELETE" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    setFeedback(`Tarea #${id} eliminada.`);
    await refreshAll();
  } catch (err) {
    setFeedback(`No se pudo eliminar la tarea: ${err.message}`, true);
  }
}

async function refreshAll() {
  await Promise.all([fetchRootAndHealth(), fetchTasks()]);
}

el.saveApiUrl.addEventListener("click", () => {
  apiUrl = el.apiUrlInput.value.trim().replace(/\/$/, "");
  localStorage.setItem(STORAGE_KEY, apiUrl);
  refreshAll();
});

el.refreshBtn.addEventListener("click", () => {
  refreshAll();
});

el.taskForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = el.taskTitle.value.trim();
  if (title) createTask(title);
});

refreshAll();
