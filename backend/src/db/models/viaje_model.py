from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from src.db.connection import Base

ESTADO_PENDIENTE = "pendiente"
ESTADO_ASIGNADO = "asignado"
ESTADO_EN_CURSO = "en_curso"
ESTADO_FINALIZADO = "finalizado"
ESTADO_CANCELADO = "cancelado"
ESTADO_SIN_CONDUCTOR = "sin_conductor"


class Viaje(Base):
    __tablename__ = "viajes"

    id = Column(Integer, primary_key=True)
    pasajero_id = Column(Integer, ForeignKey("pasajeros.id"), nullable=False)
    conductor_id = Column(Integer, ForeignKey("conductores.id"), nullable=True)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"), nullable=True)
    metodo_pago_id = Column(Integer, ForeignKey("metodos_pago.id"), nullable=False)
    categoria = Column(String, nullable=False)
    origen = Column(Text, nullable=False)
    destino = Column(Text, nullable=False)
    distancia_km = Column(Numeric(10, 2), nullable=False)
    fecha_solicitud = Column(DateTime, server_default=func.now())
    fecha_inicio = Column(DateTime, nullable=True)
    fecha_fin = Column(DateTime, nullable=True)
    estado = Column(String, nullable=False, default=ESTADO_PENDIENTE)
    tarifa_final = Column(Numeric(10, 2), nullable=False)

    pasajero = relationship("Pasajero")
    conductor = relationship("Conductores")
    cargos = relationship("Cargo", order_by="Cargo.id")
