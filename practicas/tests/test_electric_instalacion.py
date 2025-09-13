import pytest
from practicas.tests.electric_instalacion import (
    resistencia_serie,
    resistencia_paralelo,
    calcular_corriente,
    circuito_sobrecargado,
)

def test_resistencia_serie():
    assert resistencia_serie([10, 20, 30]) == 60
    assert resistencia_serie([5]) == 5
    with pytest.raises(ValueError):
        resistencia_serie([])

def test_resistencia_paralelo():
    assert round(resistencia_paralelo([10, 20]), 2) == 6.67
    assert resistencia_paralelo([5]) == 5
    with pytest.raises(ValueError):
        resistencia_paralelo([])

def test_calcular_corriente():
    assert calcular_corriente(10, 5) == 2
    with pytest.raises(ValueError):
        calcular_corriente(12, 0)

def test_circuito_sobrecargado():
    assert circuito_sobrecargado(12, 6, 1) is True
    assert circuito_sobrecargado(12, 12, 2) is False
