from datetime import datetime
from decimal import Decimal

from sqlalchemy.orm import Session

from src.db.models.viaje_model import (
    ESTADO_ASIGNADO,
    ESTADO_CANCELADO,
    ESTADO_EN_CURSO,
    ESTADO_FINALIZADO,
    ESTADO_PENDIENTE,
    ESTADO_SIN_CONDUCTOR,
)
from src.dtos.viaje_dto import CreateViajeDTO, ViajeResponseDTO
from src.mappers.viaje_mapper import to_viaje_response
from src.repositories.conductores_repository import ConductoresRepository
from src.repositories.pasajero_repository import PasajeroRepository
from src.repositories.tarifa_repository import TarifaRepository
from src.repositories.vehiculo_repository import VehiculoRepository
from src.repositories.viaje_repository import ViajeRepository
from src.utils.errors import BadRequestError, ConflictError, NotFoundError

KM_TARIFA_COMPLETA = 20
PENALIDAD_CANCELACION = Decimal("500")


class ViajeService:
    def __init__(self, db: Session):
        self.repo = ViajeRepository(db)
        self.pasajero_repo = PasajeroRepository(db)
        self.conductor_repo = ConductoresRepository(db)
        self.vehiculo_repo = VehiculoRepository(db)
        self.tarifa_repo = TarifaRepository(db)

    def list_all(self, estado: str | None = None) -> list[ViajeResponseDTO]:
        return [to_viaje_response(v) for v in self.repo.list_all(estado)]

    def get(self, viaje_id: int) -> ViajeResponseDTO:
        return to_viaje_response(self._buscar(viaje_id))

    def _buscar(self, viaje_id: int):
        viaje = self.repo.get_by_id(viaje_id)
        if viaje is None:
            raise NotFoundError(f"No existe el viaje {viaje_id}")
        return viaje

    # ----------------------------------------------------------------- PRÁCTICA 2 (HU5)
    def create(self, dto: CreateViajeDTO) -> ViajeResponseDTO:
        # TODO:
        #   1. El pasajero tiene que existir                                  -> NotFoundError (404)
        #   2. El método de pago tiene que existir                            -> NotFoundError (404)
        #      y ser de ese pasajero                                          -> BadRequestError (400)
        #   3. Origen y destino distintos (sin importar mayúsculas/espacios)  -> BadRequestError (400)
        #   4. El pasajero no puede tener otro viaje pendiente/asignado/en curso -> ConflictError (409)
        #   5. Buscar la tarifa de la categoría y calcular el precio:
        #        precio_base + precio_por_km * km   (los km que pasan de KM_TARIFA_COMPLETA, a mitad de precio)
        #   6. Crear el viaje (estado pendiente) con el repository y devolver el DTO.
        #   Ojo: los precios son Decimal. Para pasar distancia_km a Decimal: Decimal(str(dto.distancia_km))
        raise NotImplementedError()

    # ----------------------------------------------------------------- HU6 (ejemplo resuelto)
    def asignar(self, viaje_id: int) -> ViajeResponseDTO:
        viaje = self._buscar(viaje_id)
        if viaje.estado != ESTADO_PENDIENTE:
            raise ConflictError("Solo se asignan viajes pendientes")

        for conductor in self.conductor_repo.list_disponibles():
            vehiculo = self.vehiculo_repo.get_by_conductor_y_categoria(conductor.id, viaje.categoria)
            if vehiculo is not None:
                viaje.conductor_id = conductor.id
                viaje.vehiculo_id = vehiculo.id
                viaje.estado = ESTADO_ASIGNADO
                conductor.disponible = False
                return to_viaje_response(self.repo.save(viaje))   # un solo commit guarda viaje y conductor

        viaje.estado = ESTADO_SIN_CONDUCTOR
        return to_viaje_response(self.repo.save(viaje))

    # ----------------------------------------------------------------- HU7 (ejemplo resuelto)
    def iniciar(self, viaje_id: int) -> ViajeResponseDTO:
        viaje = self._buscar(viaje_id)
        if viaje.estado != ESTADO_ASIGNADO:
            raise ConflictError("Solo se inicia un viaje asignado")
        viaje.estado = ESTADO_EN_CURSO
        viaje.fecha_inicio = datetime.now()
        return to_viaje_response(self.repo.save(viaje))

    def finalizar(self, viaje_id: int) -> ViajeResponseDTO:
        viaje = self._buscar(viaje_id)
        if viaje.estado != ESTADO_EN_CURSO:
            raise ConflictError("Solo se finaliza un viaje en curso")
        viaje.estado = ESTADO_FINALIZADO
        viaje.fecha_fin = datetime.now()
        if viaje.conductor is not None:
            viaje.conductor.disponible = True
        return to_viaje_response(self.repo.save(viaje))

    # ----------------------------------------------------------------- PRÁCTICA 3 (HU12)
    def cancelar(self, viaje_id: int) -> ViajeResponseDTO:
        # TODO:
        #   1. Buscar el viaje (self._buscar ya tira 404 si no existe).
        #   2. Solo se cancela si está pendiente o asignado                -> ConflictError (409)
        #   3. Si estaba asignado: agregar un cargo de PENALIDAD_CANCELACION con motivo
        #      "Penalidad por cancelación tardía" y dejar al conductor disponible.
        #   4. Pasar el viaje a cancelado y guardar TODO junto con self.repo.save(viaje).
        raise NotImplementedError()
