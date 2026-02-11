from fastapi import FastAPI
from app.infraestructura.api.pacientes_controller import router

app = FastAPI(title="Microservicio Pacientes")

app.include_router(router)

# Ejecutar con:
# uvicorn app.main:app --port 8001 --reload