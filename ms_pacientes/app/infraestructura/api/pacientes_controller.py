from fastapi import APIRouter
from app.domain.pacientes import Paciente
from app.application.services.pacientes_service import PacientesService
from app.infraestructura.adapters.pacientes_repository import PacientesRepositoryMemoria

router = APIRouter()

repo = PacientesRepositoryMemoria()
service = PacientesService(repo)

# POST
@router.post("/pacientes")
def registrar_paciente(paciente: Paciente):
    return service.registrar_paciente(paciente)

# GET
@router.get("/pacientes")
def listar_pacientes():
    return service.listar_pacientes()

# DELETE
@router.delete("/pacientes/{id}")
def eliminar_paciente(id: int):
    return service.eliminar_paciente(id)