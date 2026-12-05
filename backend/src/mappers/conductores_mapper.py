from src.db.models.conductores_model import Conductores
from src.dtos.conductores_dto import ConductoresResponseDTO


def to_conductores_response(conductor: Conductores) -> ConductoresResponseDTO:
    return ConductoresResponseDTO.model_validate(conductor)
