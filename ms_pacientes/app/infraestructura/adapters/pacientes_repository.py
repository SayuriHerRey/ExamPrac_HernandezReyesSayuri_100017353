from app.application.ports.pacientes_repository import PacientesRepository
from app.domain.pacientes import Paciente

class PacientesRepositoryMemoria(PacientesRepository):

    def __init__(self):
        self.pacientes = []

    def guardar(self, paciente: Paciente):
        self.pacientes.append(paciente)
        return paciente

    def listar(self):
        return self.pacientes

    def eliminar_por_id(self, id: int):
        for paciente in self.pacientes:
            if paciente.id == id:
                self.pacientes.remove(paciente)
                return {"mensaje": "Paciente eliminado"}
        return {"error": "Paciente no encontrado"}