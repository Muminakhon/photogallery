import pytest
from fastapi.testclient import TestClient
from photo_gallery_api.main import app
from photo_gallery_api.database import Base, engine, get_db
from sqlalchemy.orm import sessionmaker
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from photo_gallery_api.main import app


# Создаём временную сессию для тестов
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Переопределяем зависимость get_db для тестов
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    # Создаём все таблицы перед тестом
    Base.metadata.create_all(bind=engine)
    yield
    # Очищаем БД после теста
    Base.metadata.drop_all(bind=engine)

def test_register_user():
    response = client.post(
        "/auth/register",
        json={"username": "testuser", "password": "testpass"}
    )
    assert response.status_code == 200
    assert response.json()["message"] == "User testuser created successfully"

def test_login_user():
    # Сначала регистрируем
    client.post("/auth/register", json={"username": "testuser", "password": "testpass"})
    # Потом логинимся
    response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "testpass"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
