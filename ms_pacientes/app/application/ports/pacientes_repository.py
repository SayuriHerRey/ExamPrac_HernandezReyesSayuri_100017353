from abc import ABC, abstractmethod
from app.domain.pacientes import Paciente

class PacientesRepository(ABC):

    @abstractmethod
    def guardar(self, paciente: Paciente):
        pass

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def eliminar_por_id(self, id: int):
        pass