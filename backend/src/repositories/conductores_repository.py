from sqlalchemy.orm import Session

from src.db.models.conductores_model import Conductores


class ConductoresRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_all(self) -> list[Conductores]:
        return self.db.query(Conductores).order_by(Conductores.id).all()

    def get_by_id(self, conductor_id: int) -> Conductores | None:
        return self.db.query(Conductores).filter(Conductores.id == conductor_id).first()

    def list_disponibles(self) -> list[Conductores]:
        return (
            self.db.query(Conductores)
            .filter(Conductores.disponible == True)  # noqa: E712
            .order_by(Conductores.calificacion_promedio.desc())
            .all()
        )

    # ----------------------------------------------------------------- PRÁCTICA 1
    def get_by_licencia(self, licencia: str) -> Conductores | None:
        # TODO: devolver el conductor con esa licencia, o None
        ...

    def create(self, nombre: str, licencia: str) -> Conductores:
        # TODO: crear el conductor (calificación 0, disponible), add + commit + refresh y devolverlo
        ...
