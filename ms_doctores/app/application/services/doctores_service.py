from app.domain.doctores import Doctores
from app.application.ports.doctores_repository import DoctoresRepository

class DoctoresService:

    def __init__(self, repository: DoctoresRepository):
        self.repository = repository

    def registrar_doctor(self, doctor: Doctores):
        return self.repository.guardar(doctor)

    def listar_doctores(self):
        return self.repository.listar()

    def eliminar_doctor(self, id_doctor: int):
        return self.repository.eliminar_por_id(id_doctor)