import pytest
from fastapi.testclient import TestClient
from practicas.tests.electric_api import app
import pytest
from practicas.tests.electric_api import Instalacion


@pytest.fixture
def cliente():
    return TestClient(app)

@pytest.fixture
def sample_instalacion_data():
    return {
        "cliente": "Daniela Rodriguez",
        "edad": 24,
        "nombre": "La Fayette",
        "telefono": 3568425169,
        "direccion": "Calle 72 #54-15",
        "estado": "pendiente",
        "fecha_acordad": "13-09-2025",
        "tipo": "residencial",
        "voltaje": 12,
        "resistencia": 6
    }

def test_registrar_instalacion(cliente, sample_instalacion_data):
    response = cliente.post("/electric/instalacion", json=sample_instalacion_data)
    assert response.status_code == 200
    data = response.json()
    assert data["cliente"] == "Daniela Rodriguez"
    assert data["corriente"] == 2  


@pytest.fixture
def sample_instalacion():
    return Instalacion(
        cliente="Daniela Rodriguez",
        edad=24,
        nombre="La Fayette",
        telefono=3568425169,
        direccion="Calle 72 #54-15",
        estado="pendiente",
        fecha_acordad="13-09-2025",
        tipo="residencial"
    )

def test_actualizar_estado(sample_instalacion):
    sample_instalacion.actualizar(estado="completada")
    assert sample_instalacion.estado == "completada"

def test_actualizar_direccion(sample_instalacion):
    sample_instalacion.actualizar(direccion="Carrera 10 #45-20")
    assert sample_instalacion.direccion == "Carrera 10 #45-20"

def test_actualizar_varios_campos(sample_instalacion):
    sample_instalacion.actualizar(estado="en proceso", tipo="industrial")
    assert sample_instalacion.estado == "en proceso"
    assert sample_instalacion.tipo == "industrial"
