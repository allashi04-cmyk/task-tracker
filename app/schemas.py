from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    project_id: int

class TaskStatusUpdate(BaseModel):
    status: str

class TimeLogCreate(BaseModel):
    duration_minutes: int = Field(..., gt=0)
    comment: Optional[str] = None

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: str
    project_name: str
    status: str
    total_minutes: int
    created_at: datetime
    updated_at: datetime