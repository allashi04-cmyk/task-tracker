from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import schemas, crud

router = APIRouter(prefix="/api/tasks", tags=["tasks"])

@router.get("/", response_model=list[schemas.TaskResponse])
def read_tasks(db: Session = Depends(get_db)):
    return crud.get_all_tasks(db)

@router.post("/", response_model=schemas.TaskResponse, status_code=201)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)

@router.post("/{task_id}/status", response_model=schemas.TaskResponse)
def change_status(task_id: int, payload: schemas.TaskStatusUpdate, db: Session = Depends(get_db)):
    return crud.update_task_status(db, task_id, payload.status)

@router.post("/{task_id}/logs")
def add_time_log(task_id: int, log: schemas.TimeLogCreate, db: Session = Depends(get_db)):
    return crud.log_time(db, task_id, log)