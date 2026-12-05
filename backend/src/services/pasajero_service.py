from sqlalchemy.orm import Session

from src.dtos.pasajero_dto import CreatePasajeroDTO, MetodoPagoResponseDTO, PasajeroResponseDTO
from src.mappers.pasajero_mapper import to_metodo_pago_response, to_pasajero_response
from src.repositories.pasajero_repository import PasajeroRepository
from src.utils.errors import ConflictError, NotFoundError


class PasajeroService:
    def __init__(self, db: Session):
        self.repo = PasajeroRepository(db)

    def list_all(self) -> list[PasajeroResponseDTO]:
        return [to_pasajero_response(p) for p in self.repo.list_all()]

    def get_by_id(self, pasajero_id: int) -> PasajeroResponseDTO:
        pasajero = self.repo.get_by_id(pasajero_id)
        if pasajero is None:
            raise NotFoundError(f"No existe el pasajero {pasajero_id}")
        return to_pasajero_response(pasajero)

    def create(self, dto: CreatePasajeroDTO) -> PasajeroResponseDTO:
        """Ejemplo completo: normaliza el email, valida que no esté repetido y crea el pasajero."""
        email = dto.email.strip().lower()
        if self.repo.get_by_email(email) is not None:
            raise ConflictError(f"Ya existe un pasajero con el email {email}")

        pasajero = self.repo.create(nombre=dto.nombre.strip(), email=email, telefono=dto.telefono.strip())
        return to_pasajero_response(pasajero)

    def metodos_pago(self, pasajero_id: int) -> list[MetodoPagoResponseDTO]:
        if self.repo.get_by_id(pasajero_id) is None:
            raise NotFoundError(f"No existe el pasajero {pasajero_id}")
        return [to_metodo_pago_response(m) for m in self.repo.list_metodos_pago(pasajero_id)]
