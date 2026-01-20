from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class TicketCreate(BaseModel):
    title: str
    description: str
    priority: str
    user: str

class TicketUpdate(BaseModel):
    assigned_to: Optional[str] = None
    priority: Optional[str] = None
    solution: Optional[str] = None