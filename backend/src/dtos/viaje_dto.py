from datetime import datetime

from pydantic import BaseModel


# ----------------------------------------------------------------- PRÁCTICA 2
class CreateViajeDTO(BaseModel):
    # TODO: los datos que el router le pasa al service para crear un viaje
    pass


# ----------------------------------------------------------------- PRÁCTICA 3
class CargoResponseDTO(BaseModel):
    # TODO: lo que ve el cliente de cada cargo: id, monto y motivo
    pass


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
    # PRÁCTICA 3 — TODO: agregar "cargos": la lista de cargos del viaje (CargoResponseDTO)
