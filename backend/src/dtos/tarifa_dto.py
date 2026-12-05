from pydantic import BaseModel


class TarifaResponseDTO(BaseModel):
    id: int
    categoria: str
    precio_base: float
    precio_por_km: float

    model_config = {"from_attributes": True}
