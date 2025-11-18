from pydantic import BaseModel
from datetime import datetime

class TodoItem(BaseModel):
    id: int
    title: str
    description: str = None
    completed: bool = False
    created_at: str
    updated_at: str = None

class TodoCreate(BaseModel):
    title: str
    description: str = None

class TodoUpdate(BaseModel):
    title: str = None
    description: str = None
    completed: bool = None

class TodoInDB(TodoItem):
    id: int

    class Config:
        from_attributes = True