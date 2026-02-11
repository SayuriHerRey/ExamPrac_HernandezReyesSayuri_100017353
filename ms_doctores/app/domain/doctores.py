from pydantic import BaseModel

class Doctores(BaseModel):
    id: int
    nombre: str
    especialidad: str