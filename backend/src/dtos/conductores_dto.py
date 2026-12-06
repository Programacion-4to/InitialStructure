from pydantic import BaseModel


# ----------------------------------------------------------------- PRÁCTICA 1
class CreateConductoresDTO(BaseModel):
    # TODO: los datos que el router le pasa al service para crear un conductor
    pass


class ConductoresResponseDTO(BaseModel):
    id: int
    nombre: str
    licencia: str
    calificacion_promedio: float
    disponible: bool

    model_config = {"from_attributes": True}
