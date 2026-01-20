from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager
from .database import SessionLocal, engine, Base
from . import crud, models, schemas

Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    db = SessionLocal()
    if not crud.get_user(db, "admin"):
        db.add(models.User(username="admin", email="admin@test.com", password="admin123", role="admin"))
    for i in range(1, 11):
        if not crud.get_user(db, f"staff{i}"):
            db.add(models.User(username=f"staff{i}", email=f"s{i}@test.com", password=f"staff{i}123", role="staff"))
    db.commit(); db.close()
    yield

app = FastAPI(lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def get_db():
    db = SessionLocal(); yield db; db.close()

@app.post("/login")
async def login(data: dict, db: Session = Depends(get_db)):
    u = crud.get_user(db, data['username'])
    if not u or u.password != data['password']: raise HTTPException(401)
    return {"username": u.username, "role": u.role}

@app.post("/register")
async def register(u: schemas.UserCreate, db: Session = Depends(get_db)):
    db.add(models.User(**u.model_dump(), role="user")); db.commit(); return {"status": "success"}

@app.get("/tickets")
async def get_all(db: Session = Depends(get_db)): return db.query(models.Ticket).all()

@app.post("/tickets")
async def add(t: schemas.TicketCreate, db: Session = Depends(get_db)): return crud.create_ticket(db, t)

@app.put("/tickets/{tid}")
async def update(tid: int, data: schemas.TicketUpdate, db: Session = Depends(get_db)): return crud.update_ticket(db, tid, data)