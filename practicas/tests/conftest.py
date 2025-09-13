import sys
import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from practicas.main import app, get_db
from practicas.database import Base   # type: ignore
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_electric.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def client():
    from practicas.main import app  
    with app.test_client() as client:
        yield client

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
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
