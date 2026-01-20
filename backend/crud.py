from sqlalchemy.orm import Session
from . import models, schemas

def get_user(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_ticket(db: Session, t: schemas.TicketCreate):
    db_t = models.Ticket(title=t.title, description=t.description, priority=t.priority, created_by=t.user)
    db.add(db_t)
    db.commit()
    return db_t

def update_ticket(db: Session, tid: int, data: schemas.TicketUpdate):
    tk = db.query(models.Ticket).filter(models.Ticket.id == tid).first()
    if tk:
        if data.assigned_to: tk.assigned_to = data.assigned_to
        if data.priority: tk.priority = data.priority
        if data.solution: 
            tk.solution = data.solution
            tk.status = "Resolved"
        db.commit()
    return tk