from src.db.models.tarifa_model import Tarifa
from src.dtos.tarifa_dto import TarifaResponseDTO


def to_tarifa_response(tarifa: Tarifa) -> TarifaResponseDTO:
    return TarifaResponseDTO.model_validate(tarifa)
