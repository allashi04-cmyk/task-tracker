from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models, schemas

# 🚦 Матрица допустимых переходов статусов
VALID_TRANSITIONS = {
    "new": ["in_progress", "postponed"],
    "in_progress": ["completed", "postponed"],
    "completed": [],
    "postponed": ["in_progress"]
}

def _format_task(task: models.Task) -> schemas.TaskResponse:
    total = sum(log.duration_minutes for log in task.time_logs)
    return schemas.TaskResponse(
        id=task.id,
        title=task.title,
        project_name=task.project.name,
        status=task.status,
        total_minutes=total,
        created_at=task.created_at,
        updated_at=task.updated_at
    )

def get_all_tasks(db: Session) -> list[schemas.TaskResponse]:
    return [_format_task(t) for t in db.query(models.Task).order_by(models.Task.id.desc()).all()]

def create_task(db: Session, data: schemas.TaskCreate) -> schemas.TaskResponse:
    proj = db.query(models.Project).filter(models.Project.id == data.project_id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Проект не найден")
    
    task = models.Task(**data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return _format_task(task)

def update_task_status(db: Session, task_id: int, new_status: str) -> schemas.TaskResponse:
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
        
    if new_status not in VALID_TRANSITIONS.get(task.status, []):
        raise HTTPException(status_code=400, detail=f"Переход {task.status} -> {new_status} запрещён правилами")
        
    task.status = new_status
    db.commit()
    db.refresh(task)
    return _format_task(task)

def log_time(db: Session, task_id: int, data: schemas.TimeLogCreate) -> dict:
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    if task.status in ("new", "postponed"):
        raise HTTPException(status_code=400, detail="Нельзя логировать время для задач в статусах 'new' или 'postponed'")
        
    log = models.TimeLog(task_id=task_id, **data.model_dump())
    db.add(log)
    db.commit()
    db.refresh(task)
    return {"detail": "ok", "total_minutes": sum(l.duration_minutes for l in task.time_logs)}