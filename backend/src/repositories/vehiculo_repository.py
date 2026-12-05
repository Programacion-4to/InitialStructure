from sqlalchemy.orm import Session

from src.db.models.vehiculo_model import Vehiculo


class VehiculoRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_conductor_y_categoria(self, conductor_id: int, categoria: str) -> Vehiculo | None:
        return (
            self.db.query(Vehiculo)
            .filter(Vehiculo.conductor_id == conductor_id, Vehiculo.categoria == categoria)
            .first()
        )
