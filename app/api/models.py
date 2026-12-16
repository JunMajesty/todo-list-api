"""Schemas forked from https://github.com/CloudBytes-Academy/todo-api-fastapi."""
from datetime import datetime
from pydantic import BaseModel, Field

class TodoSchema(BaseModel):
    title: str = Field(..., max_length=255)

class TodoDB(TodoSchema):
    id: int
    created_date: datetime | None = None
