from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from app.database import init_db
from app.routers.tasks import router as tasks_router

app = FastAPI(title="Task Tracker", version="1.0.0")
app.include_router(tasks_router)
app.mount("/static", StaticFiles(directory="static"), name="static")
init_db()

@app.get("/")
async def serve_index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())