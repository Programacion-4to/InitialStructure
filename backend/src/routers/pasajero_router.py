from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.db.connection import get_db
from src.dtos.pasajero_dto import CreatePasajeroDTO, MetodoPagoResponseDTO, PasajeroResponseDTO
from src.schemas.pasajero_schema import CreatePasajeroSchema
from src.services.pasajero_service import PasajeroService

router = APIRouter(prefix="/pasajeros", tags=["pasajeros"])


@router.get("/", response_model=list[PasajeroResponseDTO])
def list_pasajeros(db: Session = Depends(get_db)):
    return PasajeroService(db).list_all()


@router.get("/{pasajero_id}", response_model=PasajeroResponseDTO)
def get_pasajero(pasajero_id: int, db: Session = Depends(get_db)):
    return PasajeroService(db).get_by_id(pasajero_id)


@router.post("/", response_model=PasajeroResponseDTO, status_code=status.HTTP_201_CREATED)
def create_pasajero(payload: CreatePasajeroSchema, db: Session = Depends(get_db)):
    """Ejemplo completo: valida con Schema, arma DTO, llama al service."""
    dto = CreatePasajeroDTO(**payload.model_dump())
    return PasajeroService(db).create(dto)


@router.get("/{pasajero_id}/metodos-pago", response_model=list[MetodoPagoResponseDTO])
def list_metodos_pago(pasajero_id: int, db: Session = Depends(get_db)):
    return PasajeroService(db).metodos_pago(pasajero_id)
