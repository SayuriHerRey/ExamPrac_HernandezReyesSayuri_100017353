from fastapi import FastAPI
from app.infraestructura.api.doctores_controller import router

app = FastAPI(title="Microservicio Doctor")

app.include_router(router)

# Ejecutar:
# uvicorn main:app --port 8002 --reload