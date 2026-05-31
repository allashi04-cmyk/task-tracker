from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI(title="Task Tracker Mock")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Тестовые данные, идентичные структуре фронтенда
MOCK_TASKS = [
    {"id": 1, "title": "Настроить CI/CD", "project_name": "Проект Alpha", "status": "new", "total_minutes": 0},
    {"id": 2, "title": "Рефакторинг моделей", "project_name": "Проект Beta", "status": "in_progress", "total_minutes": 45}
]

@app.get("/")
async def index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/tasks")
async def get_tasks():
    return MOCK_TASKS

@app.post("/api/tasks")
async def create_task(payload: dict):
    new_id = max(t["id"] for t in MOCK_TASKS) + 1 if MOCK_TASKS else 1
    MOCK_TASKS.append({
        "id": new_id,
        "title": payload.get("title", "Без названия"),
        "project_name": "Test Project",
        "status": "new",
        "total_minutes": 0
    })
    return {"id": new_id, "status": "created"}

@app.post("/api/tasks/{task_id}/status")
async def update_status(task_id: int, payload: dict):
    for t in MOCK_TASKS:
        if t["id"] == task_id:
            t["status"] = payload.get("status", t["status"])
            return {"detail": "ok", "new_status": t["status"]}
    return {"detail": "Task not found"}

@app.post("/api/tasks/{task_id}/logs")
async def log_time(task_id: int, payload: dict):
    for t in MOCK_TASKS:
        if t["id"] == task_id:
            t["total_minutes"] = (t.get("total_minutes") or 0) + payload.get("duration_minutes", 0)
            return {"detail": "ok"}
    return {"detail": "Task not found"}