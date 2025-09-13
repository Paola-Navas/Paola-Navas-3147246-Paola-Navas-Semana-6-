def resistencia_serie(resistencias):
    if not resistencias:
        raise ValueError("Debe haber al menos una resistencia")
    return sum(resistencias)


def resistencia_paralelo(resistencias):
    if not resistencias:
        raise ValueError("Debe haber al menos una resistencia")
    return 1 / sum(1 / r for r in resistencias if r != 0)


def calcular_corriente(voltaje, resistencia):
    if resistencia <= 0:
        raise ValueError("La resistencia debe ser mayor a 0")
    return voltaje / resistencia


def circuito_sobrecargado(voltaje, resistencia, limite_corriente):
    corriente = calcular_corriente(voltaje, resistencia)
    return corriente > limite_corriente
