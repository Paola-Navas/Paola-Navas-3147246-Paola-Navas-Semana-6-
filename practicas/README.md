# Mi Primera API FastAPI - Bootcamp

**👤 Desarrollador**: Paola Navas
**📧 Email**: Paola-Navas@users.noreply.github.com
**� Privacidad**: Email configurado según mejores prácticas de GitHub
**�📅 Fecha de creación**: 2025-08-02 15:37:01
**📂 Ruta del proyecto**: /c/Users/Aprendiz/paola-navas-bootcamp/mi-primera-api-fastapi
**💻 Equipo de trabajo**: BOGDFPCGMP5669

## 🔧 Configuración Local

Este proyecto está configurado para trabajo en equipo compartido:

- **Entorno virtual aislado**: `env/`
- **Configuración Git local**: Solo para este proyecto
- **Dependencias independientes**: No afecta otras instalaciones

## 🚀 Instalación y Ejecución

```bash
# 1. Activar entorno virtual personal
source env-personal/bin/activate

# 2. Instalar dependencias (si es necesario)
pip install -r requirements.txt

# 3. Ejecutar servidor de desarrollo
uvicorn main:app --reload --port 8000
```

## 📝 Notas del Desarrollador

- **Configuración Git**: Local únicamente, no afecta configuración global
- **Email de GitHub**: Configurado con email privado para proteger información personal
- **Entorno aislado**: Todas las dependencias en env-personal/
- **Puerto por defecto**: 8000 (cambiar si hay conflictos)
- **Estado del bootcamp**: Semana 1 - Configuración inicial

## 🛠️ Troubleshooting Personal

- Si el entorno virtual no se activa: `rm -rf env-personal && python3 -m env env-personal`
- Si hay conflictos de puerto: cambiar --port en uvicorn
- Si Git no funciona: verificar `git config user.name` y `git config user.email`
- Si necesitas cambiar el email: usar el email privado de GitHub desde Settings → Emails

## Relfexion final semana 1
- Esta semana aprendí qué es una API REST y cómo crear una con FastAPI. Logré instalar el entorno, ejecutar el servidor local y ver la documentación automática en /docs. Me pareció muy útil ver los endpoints funcionando desde el navegador y entender cómo se comunican las aplicaciones a través de HTTP.

## Relfexion final semana 2
- Con Pydantic, la API solo acepta datos bien formateados, lo que hace que mi código sea más seguro y fácil de arreglar cuando hay problemas

- También integré parámetros de ruta y query para hacer los endpoints más flexibles y añadí modelos de respuesta para estructurar mejor la información que envío. Me ayudó mucho entender cómo hacer la API más profesional y fácil de mantener, comparado con la simplicidad de la semana pasada.

- Esta semana aprendí a validar automáticamente los datos con Pydantic, mejorando la seguridad y confiabilidad de la API. También usé type hints para mejorar la claridad del código y creé endpoints con parámetros en ruta y query para hacer la API más flexible y potente.

- En conclusión Con Pydantic, la API solo acepta datos bien formateados, lo que hace que el código sea más seguro y fácil de mantener. Integré parámetros de ruta y query para hacer los endpoints más flexibles. Añadí modelos de respuesta para estructurar mejor la información que la API envía. Entendí cómo hacer la API más profesional y mantenible, comparado con la simplicidad inicial. 

## Relfexion final semana 3
- Entendí que Pydantic no solo organiza los datos, sino que también evita errores desde el inicio. Si un cliente envía información incorrecta, la API responde con mensajes claros y consistentes, lo que me da más control y confianza en el sistema.

- Aprendí a usar HTTPException con códigos de estado apropiados. Antes, solo devolvía respuestas genéricas, pero ahora mis endpoints diferencian entre un error de cliente (400) y un error de recurso no encontrado (404). Esto mejora la experiencia para los usuarios de la API.

- Descubrí que separar los endpoints en archivos organizados (por ejemplo, routers/products.py) facilita la lectura del código y el mantenimiento. Tener CRUD completo (GET, POST, PUT, DELETE) me mostró lo poderoso que es seguir las convenciones REST para que cualquier persona pueda entender y consumir la API fácilmente.

## Relfexion final semana 4
- Esta semana entendí la importancia de las pruebas unitarias con pytest. Al principio parecía innecesario, pero me di cuenta de que permiten detectar errores antes de que afecten a todo el sistema. Me dio más confianza en cada cambio que hacía en la API.

- Trabajar con SQLite me ayudó a comprender cómo se conectan los modelos con la base de datos real. Aunque es una base ligera, descubrí que es suficiente para prototipos y pruebas. Aprendí a manejar migraciones básicas y a separar la base de datos de desarrollo de la de pruebas.

- Aprendí a estructurar mejor el proyecto separando models.py, schemas.py, crud.py y main.py. Esto me mostró que un proyecto organizado facilita el trabajo en equipo y hace más sencillo escalar la API. Ahora siento que la API está más cercana a un proyecto profesional que a un ejercicio de aprendizaje.

## Relfexion final semana 5
- Esta semana comprendí la diferencia entre autenticación y autorización. Antes los veía como lo mismo, pero al trabajar con JWT y roles entendí que uno valida la identidad del usuario y el otro controla sus permisos dentro del sistema.

- Implementar hashing de contraseñas me hizo ver la importancia de la seguridad en un sistema real. Ya no se trata solo de que los usuarios puedan iniciar sesión, sino de garantizar que su información esté protegida incluso en caso de filtraciones.

- Proteger endpoints y crear roles me enseñó a pensar en escenarios reales de uso. Ahora sé cómo restringir accesos y cómo darle diferentes niveles de permisos a los usuarios, lo cual me hizo sentir que la API pasó de ser un proyecto básico a un sistema mucho más robusto y profesional.

## Relfexion final semana 6
- Este trabajo me permitió profundizar en las reglas y particularidades de mi dominio de negocio, aplicando tests que verifican que la lógica funcione correctamente según las necesidades reales.

- Crear fixtures, módulos de test y un pytest.ini me enseñó que una buena organización evita errores, facilita la ejecución de tests y mejora la comprensión del código por otros.

- Implementar tests específicos y documentar casos de error me hizo comprender cómo el testing asegura calidad, previene fallos y permite demostrar profesionalismo en el desarrollo de software.