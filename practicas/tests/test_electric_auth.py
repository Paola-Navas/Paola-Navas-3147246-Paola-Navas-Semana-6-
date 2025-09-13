import pytest
from fastapi.testclient import TestClient
from practicas.tests.electric_api import app

@pytest.fixture
def cliente():
    return TestClient(app)

def test_login_exitoso(cliente):
    response = cliente.post("/login?username=paola&password=1234")
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_fallido(cliente):
    response = cliente.post("/login?username=paola&password=wrong")
    assert response.status_code == 401

def test_acceso_protegido(cliente):
    login = cliente.post("/login?username=paola&password=1234")
    token = login.json()["access_token"]

    response = cliente.get("/protected/electricidad", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert "Acceso autorizado" in response.json()["mensaje"]

    response_fail = cliente.get("/protected/electricidad", headers={"Authorization": "Bearer invalido"})
    assert response_fail.status_code == 401
