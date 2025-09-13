import sys
import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

Base = declarative_base()


# Importar la app de electric_api
from practicas.tests.electric_api import app as electric_api_app

# Montar la app de electric_api en la app principal
app = electric_api_app

def get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_electric.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session")
def db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def session(db):
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def client(session):
    def override_get_db():
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def sample_instalacion_data():
    return {
        "direccion": "Calle 123 #45-67",
        "estado": "pendiente",
        "potencia_kw": 5.5,
        "responsable": "Juan Pérez",
        "tipo_instalacion": "residencial",
    }


@pytest.fixture
def auth_headers(client):
    client.post("/auth/register", json={
        "username": "admin_electric",
        "password": "test123",
        "role": "admin"
    })
    login_response = client.post("/login?username=admin_electric&password=test123")
    print("login_response.json() =>", login_response.json())
    token = login_response.json().get("access_token")
    if not token:
        raise RuntimeError(f"No access_token in login response: {login_response.json()}")
    return {"Authorization": f"Bearer {token}"}
