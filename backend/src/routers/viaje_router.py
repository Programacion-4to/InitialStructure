from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.db.connection import get_db
from src.dtos.viaje_dto import CreateViajeDTO, ViajeResponseDTO
from src.schemas.viaje_schema import CreateViajeSchema
from src.services.viaje_service import ViajeService

router = APIRouter(prefix="/viajes", tags=["viajes"])


@router.get("/", response_model=list[ViajeResponseDTO])
def list_viajes(estado: str | None = None, db: Session = Depends(get_db)):
    """Lista los viajes. Se puede filtrar con ?estado=pendiente"""
    return ViajeService(db).list_all(estado)


@router.get("/{viaje_id}", response_model=ViajeResponseDTO)
def get_viaje(viaje_id: int, db: Session = Depends(get_db)):
    return ViajeService(db).get(viaje_id)


@router.post("/", response_model=ViajeResponseDTO, status_code=status.HTTP_201_CREATED)
def solicitar_viaje(payload: CreateViajeSchema, db: Session = Depends(get_db)):
    # PRÁCTICA 2 — TODO: pasar el schema a CreateViajeDTO y llamar a ViajeService.create
    raise NotImplementedError()


@router.post("/{viaje_id}/asignar", response_model=ViajeResponseDTO)
def asignar_conductor(viaje_id: int, db: Session = Depends(get_db)):
    return ViajeService(db).asignar(viaje_id)


@router.post("/{viaje_id}/iniciar", response_model=ViajeResponseDTO)
def iniciar_viaje(viaje_id: int, db: Session = Depends(get_db)):
    return ViajeService(db).iniciar(viaje_id)


@router.post("/{viaje_id}/finalizar", response_model=ViajeResponseDTO)
def finalizar_viaje(viaje_id: int, db: Session = Depends(get_db)):
    return ViajeService(db).finalizar(viaje_id)


@router.post("/{viaje_id}/cancelar", response_model=ViajeResponseDTO)
def cancelar_viaje(viaje_id: int, db: Session = Depends(get_db)):
    # PRÁCTICA 3 — TODO: llamar a ViajeService.cancelar (mirá /asignar, /iniciar y /finalizar)
    raise NotImplementedError()
