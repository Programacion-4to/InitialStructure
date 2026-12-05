from sqlalchemy.orm import Session

from src.db.models.tarifa_model import Tarifa


class TarifaRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_all(self) -> list[Tarifa]:
        return self.db.query(Tarifa).order_by(Tarifa.precio_base).all()

    def get_by_categoria(self, categoria: str) -> Tarifa | None:
        return self.db.query(Tarifa).filter(Tarifa.categoria == categoria).first()
