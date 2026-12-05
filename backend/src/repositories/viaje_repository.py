from decimal import Decimal

from sqlalchemy.orm import Session

from src.db.models.cargo_model import Cargo
from src.db.models.viaje_model import ESTADO_ASIGNADO, ESTADO_EN_CURSO, ESTADO_PENDIENTE, Viaje


class ViajeRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_all(self, estado: str | None = None) -> list[Viaje]:
        query = self.db.query(Viaje)
        if estado:
            query = query.filter(Viaje.estado == estado)
        return query.order_by(Viaje.id.desc()).all()

    def get_by_id(self, viaje_id: int) -> Viaje | None:
        return self.db.query(Viaje).filter(Viaje.id == viaje_id).first()

    def save(self, viaje: Viaje) -> Viaje:
        """Guarda TODOS los cambios pendientes de la sesión (el viaje y lo que se haya modificado junto con él)."""
        self.db.add(viaje)
        self.db.commit()
        self.db.refresh(viaje)
        return viaje

    # ----------------------------------------------------------------- PRÁCTICA 2
    def get_activo_de_pasajero(self, pasajero_id: int) -> Viaje | None:
        # TODO: devolver un viaje del pasajero en estado pendiente, asignado o en curso (o None).
        #   Pista: Viaje.estado.in_([...])
        ...

    def create(self, pasajero_id: int, metodo_pago_id: int, categoria: str, origen: str,
               destino: str, distancia_km: Decimal, tarifa_final: Decimal) -> Viaje:
        # TODO: crear el Viaje en estado ESTADO_PENDIENTE, add + commit + refresh y devolverlo
        ...

    # ----------------------------------------------------------------- PRÁCTICA 3
    def agregar_cargo(self, viaje_id: int, monto: Decimal, motivo: str) -> None:
        """Agrega el cargo a la sesión SIN hacer commit: se guarda con el próximo save()."""
        # TODO: crear el Cargo y agregarlo a la sesión (sin commit)
        ...
