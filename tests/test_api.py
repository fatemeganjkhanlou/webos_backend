import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.database import Base, get_db
from app.main import app

USER = {"username": "tester", "password": "test12345"}


# هر تست یک پایگاه داده‌ی موقت و خالی دارد
@pytest.fixture
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False},
                           poolclass=StaticPool)
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(bind=engine)

    def temp_db():
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = temp_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_health(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["success"] is True


def test_duplicate_user(client):
    assert client.post("/api/v1/users", json=USER).status_code == 201
    assert client.post("/api/v1/users", json=USER).status_code == 409


def test_wrong_password(client):
    client.post("/api/v1/users", json=USER)
    response = client.post("/api/v1/auth/login",
                           json={"username": "tester", "password": "wrong-pass"})
    assert response.status_code == 401


def test_users_need_token(client):
    assert client.get("/api/v1/users").status_code in (401, 403)


def test_login_and_list(client):
    client.post("/api/v1/users", json=USER)
    token = client.post("/api/v1/auth/login", json=USER).json()["data"]["token"]
    response = client.get("/api/v1/users",
                          headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["data"][0]["username"] == "tester"
