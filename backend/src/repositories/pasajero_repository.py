from sqlalchemy.orm import Session

from src.db.models.metodo_pago_model import MetodoPago
from src.db.models.pasajero_model import Pasajero


class PasajeroRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_all(self) -> list[Pasajero]:
        return self.db.query(Pasajero).order_by(Pasajero.id).all()

    def get_by_id(self, pasajero_id: int) -> Pasajero | None:
        return self.db.query(Pasajero).filter(Pasajero.id == pasajero_id).first()

    def get_by_email(self, email: str) -> Pasajero | None:
        return self.db.query(Pasajero).filter(Pasajero.email == email).first()

    def create(self, nombre: str, email: str, telefono: str) -> Pasajero:
        pasajero = Pasajero(nombre=nombre, email=email, telefono=telefono)
        self.db.add(pasajero)
        self.db.commit()
        self.db.refresh(pasajero)
        return pasajero

    def list_metodos_pago(self, pasajero_id: int) -> list[MetodoPago]:
        return self.db.query(MetodoPago).filter(MetodoPago.pasajero_id == pasajero_id).order_by(MetodoPago.id).all()

    def get_metodo_pago(self, metodo_pago_id: int) -> MetodoPago | None:
        return self.db.query(MetodoPago).filter(MetodoPago.id == metodo_pago_id).first()
