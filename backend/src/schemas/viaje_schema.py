from typing import Literal

from pydantic import BaseModel, Field


class CreateViajeSchema(BaseModel):
    pasajero_id: int
    metodo_pago_id: int
    categoria: Literal["economico", "confort", "premium"]
    origen: str = Field(min_length=2)
    destino: str = Field(min_length=2)
    distancia_km: float = Field(gt=0, le=200)
