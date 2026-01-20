from sqlalchemy import Column, Integer, String, Text
from .database import Base
# (Remove the line: class Base(DeclarativeBase): pass if it exists there)
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    email = Column(String)
    password = Column(String)
    role = Column(String)

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    priority = Column(String, default="Low")
    status = Column(String, default="Open")
    assigned_to = Column(String, default="Unassigned")
    solution = Column(Text, default="Pending")
    created_by = Column(String)