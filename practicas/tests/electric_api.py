
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Electricidad Instalación API con Clientes")

# Simulación de almacenamiento en memoria
INSTALACIONES = {}
NEXT_ID = 1

# Endpoint para crear una instalación
@app.post("/electric_instalaciones/", status_code=status.HTTP_201_CREATED)
def crear_instalacion(data: dict):
    # Validación básica
    if not data.get("direccion") or data.get("estado") == "desconocido" or data.get("potencia_kw", 0) < 0:
        from fastapi import HTTPException
        raise HTTPException(status_code=422, detail="Datos inválidos para la instalación")
    global NEXT_ID
    instalacion_id = NEXT_ID
    NEXT_ID += 1
    INSTALACIONES[instalacion_id] = data
    return {"id": instalacion_id, **data}

# Endpoint para obtener una instalación por ID
@app.get("/electric_instalaciones/{instalacion_id}")
def obtener_instalacion(instalacion_id: int):
    instalacion = INSTALACIONES.get(instalacion_id)
    if not instalacion:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="instalacion no encontrada")
    return {"id": instalacion_id, **instalacion}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

USERS = {
    "paola": "1234",
    "admin_electric": "test123"
}
TOKENS = {
    "paola": "tokenpaola",
    "admin_electric": "tokenadmin"
}

class Instalacion(BaseModel):
    cliente: str
    edad: int
    nombre: str
    telefono: int
    direccion: str
    estado: str
    fecha_acordad: str
    tipo: str
    voltaje: Optional[float] = None
    resistencia: Optional[float] = None

@app.post("/electric/instalacion")
def registrar_instalacion(data: Instalacion):
    corriente = None
    if data.voltaje and data.resistencia and data.resistencia > 0:
        corriente = round(data.voltaje / data.resistencia, 2)

    return {
        "cliente": data.cliente,
        "nombre": data.nombre,
        "tipo": data.tipo,
        "estado": data.estado,
        "corriente": corriente
    }

@app.post("/login")
def login(username: str, password: str):
    if username in USERS and USERS[username] == password:
        return {"access_token": TOKENS[username], "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Credenciales inválidas")

@app.get("/protected/electricidad")
def acceso_protegido(token: str = Depends(oauth2_scheme)):
    if token in TOKENS.values():
        return {"mensaje": "Acceso autorizado a zona eléctrica 🔌"}
    raise HTTPException(status_code=401, detail="Token inválido")

class Instalacion:
    def __init__(self, cliente, edad, nombre, telefono, direccion, estado, fecha_acordad, tipo):
        self.cliente = cliente
        self.edad = edad
        self.nombre = nombre
        self.telefono = telefono
        self.direccion = direccion
        self.estado = estado
        self.fecha_acordad = fecha_acordad
        self.tipo = tipo

    def actualizar(self, **kwargs):
        """Permite actualizar uno o varios campos de la instalación"""
        for campo, valor in kwargs.items():
            if hasattr(self, campo):
                setattr(self, campo, valor)
        return self
