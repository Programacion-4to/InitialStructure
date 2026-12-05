from sqlalchemy.orm import Session

from src.dtos.tarifa_dto import TarifaResponseDTO
from src.mappers.tarifa_mapper import to_tarifa_response
from src.repositories.tarifa_repository import TarifaRepository


class TarifaService:
    def __init__(self, db: Session):
        self.repo = TarifaRepository(db)

    def list_all(self) -> list[TarifaResponseDTO]:
        return [to_tarifa_response(t) for t in self.repo.list_all()]
