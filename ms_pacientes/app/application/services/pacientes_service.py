from app.domain.pacientes import Paciente
from app.application.ports.pacientes_repository import PacientesRepository

class PacientesService:

    def __init__(self, repository: PacientesRepository):
        self.repository = repository

    def registrar_paciente(self, paciente: Paciente):
        return self.repository.guardar(paciente)

    def listar_pacientes(self):
        return self.repository.listar()

    def eliminar_paciente(self, id: int):
        return self.repository.eliminar_por_id(id)