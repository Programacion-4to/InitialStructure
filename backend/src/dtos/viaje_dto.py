from datetime import datetime

from pydantic import BaseModel


class CreateViajeDTO(BaseModel):
    pasajero_id: int
    metodo_pago_id: int
    categoria: str
    origen: str
    destino: str
    distancia_km: float


class CargoResponseDTO(BaseModel):
    id: int
    monto: float
    motivo: str

    model_config = {"from_attributes": True}


class ViajeResponseDTO(BaseModel):
    id: int
    pasajero_id: int
    pasajero: str                 # nombre del pasajero
    conductor_id: int | None
    conductor: str | None         # nombre del conductor (si tiene)
    vehiculo_id: int | None
    metodo_pago_id: int
    categoria: str
    origen: str
    destino: str
    distancia_km: float
    fecha_solicitud: datetime
    fecha_inicio: datetime | None
    fecha_fin: datetime | None
    estado: str
    tarifa_final: float
    cargos: list[CargoResponseDTO]
