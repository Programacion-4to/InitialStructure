from src.db.models.metodo_pago_model import MetodoPago
from src.db.models.pasajero_model import Pasajero
from src.dtos.pasajero_dto import MetodoPagoResponseDTO, PasajeroResponseDTO


def to_pasajero_response(pasajero: Pasajero) -> PasajeroResponseDTO:
    return PasajeroResponseDTO.model_validate(pasajero)


def to_metodo_pago_response(metodo: MetodoPago) -> MetodoPagoResponseDTO:
    return MetodoPagoResponseDTO.model_validate(metodo)
