from fastapi import APIRouter
from app.domain.doctores import Doctores
from app.application.services.doctores_service import DoctoresService
from app.infraestructura.adapters.doctores_repository import DoctoresRepositoryMemoria

router = APIRouter()

repo = DoctoresRepositoryMemoria()
service = DoctoresService(repo)

# POST
@router.post("/doctores")
def registrar_doctor(doctor: Doctores):
    return service.registrar_doctor(doctor)

# GET
@router.get("/doctores")
def listar_doctores():
    return service.listar_doctores()

# DELETE
@router.delete("/doctores/{id_doctor}")
def eliminar_doctor(id_doctor: int):
    return service.eliminar_doctor(id_doctor)