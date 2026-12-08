# Tests run on a separate SQLite file, so the real PostgreSQL data is never touched.
import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"
os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key-only-for-tests-0123456789")

import pytest
from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import app
from app.seed import seed


@pytest.fixture()
def client():
    """A fresh database with the demo data for every test."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    seed()
    yield TestClient(app)
    Base.metadata.drop_all(engine)


def login(client, email):
    r = client.post("/auth/login", json={"email": email, "password": "password123"})
    return {"Authorization": "Bearer " + r.json()["access_token"]}


@pytest.fixture()
def teacher(client):
    return login(client, "teacher@mail.kz")


@pytest.fixture()
def student(client):
    return login(client, "student1@mail.kz")
