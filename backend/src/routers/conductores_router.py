from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.db.connection import get_db
from src.dtos.conductores_dto import ConductoresResponseDTO, CreateConductoresDTO
from src.schemas.conductores_schema import CreateConductoresSchema
from src.services.conductores_service import ConductoresService

router = APIRouter(prefix="/conductores", tags=["conductores"])


@router.get("/", response_model=list[ConductoresResponseDTO])
def list_conductores(db: Session = Depends(get_db)):
    return ConductoresService(db).list_all()


@router.get("/{conductor_id}", response_model=ConductoresResponseDTO)
def get_conductor(conductor_id: int, db: Session = Depends(get_db)):
    return ConductoresService(db).get_by_id(conductor_id)


@router.post("/", response_model=ConductoresResponseDTO, status_code=status.HTTP_201_CREATED)
def create_conductor(payload: CreateConductoresSchema, db: Session = Depends(get_db)):
    # PRÁCTICA 1 — TODO: pasar el schema a CreateConductoresDTO y llamar al service.
    #   Mirá cómo está hecho POST /api/pasajeros/ en pasajero_router.py
    raise NotImplementedError()
