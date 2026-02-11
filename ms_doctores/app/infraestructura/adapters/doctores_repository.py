from app.application.ports.doctores_repository import DoctoresRepository
from app.domain.doctores import Doctores

class DoctoresRepositoryMemoria(DoctoresRepository):

    def __init__(self):
        self.doctores = []

    def guardar(self, doctor: Doctores):
        self.doctores.append(doctor)
        return doctor

    def listar(self):
        return self.doctores

    def eliminar_por_id(self, id_doctor: int):
        for doctor in self.doctores:
            if doctor.id == id_doctor:
                self.doctores.remove(doctor)
                return {"mensaje": "Doctor eliminado"}
        return {"error": "Doctor no encontrado"}