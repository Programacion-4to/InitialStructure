from src.db.models.viaje_model import Viaje
from src.dtos.viaje_dto import CargoResponseDTO, ViajeResponseDTO  # noqa: F401


def to_viaje_response(viaje: Viaje) -> ViajeResponseDTO:
    return ViajeResponseDTO(
        id=viaje.id,
        pasajero_id=viaje.pasajero_id,
        pasajero=viaje.pasajero.nombre,
        conductor_id=viaje.conductor_id,
        conductor=viaje.conductor.nombre if viaje.conductor else None,
        vehiculo_id=viaje.vehiculo_id,
        metodo_pago_id=viaje.metodo_pago_id,
        categoria=viaje.categoria,
        origen=viaje.origen,
        destino=viaje.destino,
        distancia_km=viaje.distancia_km,
        fecha_solicitud=viaje.fecha_solicitud,
        fecha_inicio=viaje.fecha_inicio,
        fecha_fin=viaje.fecha_fin,
        estado=viaje.estado,
        tarifa_final=viaje.tarifa_final,
        # PRÁCTICA 3 — TODO: cargos (viaje.cargos tiene los Cargo del viaje; pasalos a CargoResponseDTO)
    )
