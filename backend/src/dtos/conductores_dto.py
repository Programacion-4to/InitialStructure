from pydantic import BaseModel


class CreateConductoresDTO(BaseModel):
    nombre: str
    licencia: str


class ConductoresResponseDTO(BaseModel):
    id: int
    nombre: str
    licencia: str
    calificacion_promedio: float
    disponible: bool

    model_config = {"from_attributes": True}
