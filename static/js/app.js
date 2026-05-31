const API_BASE = '/api';
const tasksListEl = document.getElementById('tasks-list');
const taskForm = document.getElementById('task-form');
const logModal = document.getElementById('log-modal');
const logForm = document.getElementById('log-form');
const closeModalBtn = document.getElementById('close-modal');

// Состояние
let tasks = [];

/Загрузка задач (GET) */
async function fetchTasks() {
  tasksListEl.innerHTML = '<p class="loading">Загрузка...</p>';
  try {
    const res = await fetch(`${API_BASE}/tasks`);
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${res.statusText}`);
    tasks = await res.json();
    renderTasks();
  } catch (err) {
    showToast(err.message, 'error');
    tasksListEl.innerHTML = '<p class="empty">Не удалось загрузить задачи</p>';
  }
}

/* Рендер карточек задач */
function renderTasks() {
  tasksListEl.innerHTML = '';
  if (!tasks.length) {
    tasksListEl.innerHTML = '<p class="empty">Задач пока нет. Создайте первую! </p>';
    return;
  }

  tasks.forEach(task => {
    const card = document.createElement('div');
    card.className = `task-card status-${task.status}`;
    card.innerHTML = `
      <h3>${escapeHtml(task.title)}</h3>
      <p class="meta">Проект: <strong>${escapeHtml(task.project_name || '—')}</strong></p>
      <p class="meta">Статус: <span class="status-badge">${getStatusLabel(task.status)}</span></p>
      <p class="meta">Всего: <strong>${task.total_minutes || 0} мин</strong></p>
      <div class="actions">
        <select class="status-select" data-id="${task.id}" ${task.status === 'completed' ? 'disabled' : ''}>
          <option value="new" ${task.status === 'new' ? 'selected' : ''}>Новая</option>
          <option value="in_progress" ${task.status === 'in_progress' ? 'selected' : ''}> В работе</option>
          <option value="completed" ${task.status === 'completed' ? 'selected' : ''}> Завершена</option>
          <option value="postponed" ${task.status === 'postponed' ? 'selected' : ''}> Отложена</option>
        </select>
        <button class="log-btn" data-id="${task.id}" ${['new', 'postponed'].includes(task.status) ? 'disabled' : ''}>
          + Лог времени
        </button>
      </div>
    `;
    tasksListEl.appendChild(card);
  });

  // Навешиваем обработчики
  document.querySelectorAll('.status-select').forEach(sel =>
    sel.addEventListener('change', (e) => handleStatusChange(e.target))
  );
  document.querySelectorAll('.log-btn').forEach(btn =>
    btn.addEventListener('click', () => openLogModal(btn.dataset.id))
  );
}

/* Смена статуса (POST) */
async function handleStatusChange(selectEl) {
  const taskId = selectEl.dataset.id;
  const newStatus = selectEl.value;
  const prevStatus = tasks.find(t => t.id == taskId)?.status;

  try {
    selectEl.disabled = true;
    const res = await fetch(`${API_BASE}/tasks/${taskId}/status`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ status: newStatus })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Ошибка смены статуса');
    
    showToast('Статус обновлён');
    await fetchTasks(); // Полное обновление для синхронизации total_minutes и доступных действий
  } catch (err) {
    selectEl.value = prevStatus; // Откат при ошибке
    selectEl.disabled = false;
    showToast(err.message, 'error');
  }
}

/* Создание задачи (POST) */
taskForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const title = document.getElementById('task-title').value.trim();
  const projectId = parseInt(document.getElementById('task-project').value, 10);
  const submitBtn = taskForm.querySelector('button[type="submit"]');

  try {
    submitBtn.disabled = true;
    submitBtn.textContent = 'Создание...';
    const res = await fetch(`${API_BASE}/tasks`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title, project_id: projectId })
    });
    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || 'Не удалось создать задачу');
    }
    taskForm.reset();
    showToast('Задача создана');
    await fetchTasks();
  } catch (err) {
    showToast(err.message, 'error');
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = 'Создать';
  }
});

/* Логирование времени (POST) */
window.openLogModal = (taskId) => {
  document.getElementById('log-task-id').value = taskId;
  document.getElementById('log-minutes').value = '';
  document.getElementById('log-comment').value = '';
  logModal.classList.remove('hidden');
  logModal.setAttribute('aria-hidden', 'false');
  document.getElementById('log-minutes').focus();
};

closeModalBtn.addEventListener('click', () => {
  logModal.classList.add('hidden');
  logModal.setAttribute('aria-hidden', 'true');
});

logForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const taskId = document.getElementById('log-task-id').value;
  const minutes = parseInt(document.getElementById('log-minutes').value, 10);
  const comment = document.getElementById('log-comment').value.trim();
  const submitBtn = logForm.querySelector('button[type="submit"]');

  try {
    submitBtn.disabled = true;
    submitBtn.textContent = 'Сохранение...';
    const res = await fetch(`${API_BASE}/tasks/${taskId}/logs`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ duration_minutes: minutes, comment })
    });
    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || 'Ошибка записи времени');
    }
    logModal.classList.add('hidden');
    showToast('Время записано');
    await fetchTasks();
  } catch (err) {
    showToast(err.message, 'error');
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = 'Сохранить';
  }
});

/* Утилиты */
function getStatusLabel(status) {
  return {
    new: 'Новая',
    in_progress: 'В работе',
    completed: 'Завершена',
    postponed: 'Отложена'
  }[status] || status;
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function showToast(message, type = 'success') {
  const container = document.getElementById('toast-container');
  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.textContent = message;
  container.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

// Инициализация
document.addEventListener('DOMContentLoaded', fetchTasks);