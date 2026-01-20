import pytest
from httpx import AsyncClient, ASGITransport
import os
import sys

sys.path.append(os.getcwd())
from backend.main import app, SessionLocal
from backend.models import User

@pytest.mark.asyncio
async def test_read_tickets():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/tickets")
    assert response.status_code == 200

@pytest.mark.asyncio
async def test_admin_login_logic():
    # MANUALLY ENSURE ADMIN EXISTS FOR TEST
    db = SessionLocal()
    admin = db.query(User).filter(User.username == "admin").first()
    if not admin:
        db.add(User(username="admin", email="admin@test.com", password="admin123", role="admin"))
        db.commit()
    db.close()

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/login", json={
            "username": "admin",
            "password": "admin123"
        })
    assert response.status_code == 200