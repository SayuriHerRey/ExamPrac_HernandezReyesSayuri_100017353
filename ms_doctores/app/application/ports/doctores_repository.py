from abc import ABC, abstractmethod
from app.domain.doctores import Doctores

class DoctoresRepository(ABC):

    @abstractmethod
    def guardar(self, doctor: Doctores):
        pass

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def eliminar_por_id(self, id_doctor: int):
        pass