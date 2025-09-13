import pytest

class TestElectricAPI:
    def test_create_instalacion_success(self, client, sample_instalacion_data, auth_headers):
        response = client.post(
            "/electric_instalaciones/",
            json=sample_instalacion_data,
            headers=auth_headers
        )
        assert response.status_code == 201
        data = response.json()
        assert data["direccion"] == sample_instalacion_data["direccion"]
        assert data["estado"] == sample_instalacion_data["estado"]

    def test_get_instalacion_not_found(self, client, auth_headers):
        response = client.get("/electric_instalaciones/999", headers=auth_headers)
        assert response.status_code == 404
        assert "instalacion no encontrada" in response.json()["detail"].lower()

    def test_instalacion_validation_error(self, client, auth_headers):
        invalid_data = {
            "direccion": "",
            "estado": "desconocido",  
            "potencia_kw": -10
        }
        response = client.post(
            "/electric_instalaciones/",
            json=invalid_data,
            headers=auth_headers
        )
        assert response.status_code == 422
