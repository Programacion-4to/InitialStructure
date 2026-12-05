from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.db.connection import get_db
from src.dtos.tarifa_dto import TarifaResponseDTO
from src.services.tarifa_service import TarifaService

router = APIRouter(prefix="/tarifas", tags=["tarifas"])


@router.get("/", response_model=list[TarifaResponseDTO])
def list_tarifas(db: Session = Depends(get_db)):
    return TarifaService(db).list_all()
