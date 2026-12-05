from pydantic import BaseModel


class CreatePasajeroDTO(BaseModel):
    nombre: str
    email: str
    telefono: str


class PasajeroResponseDTO(BaseModel):
    id: int
    nombre: str
    email: str
    telefono: str

    model_config = {"from_attributes": True}


class MetodoPagoResponseDTO(BaseModel):
    id: int
    pasajero_id: int
    tipo: str
    ultimos_digitos: str | None

    model_config = {"from_attributes": True}
