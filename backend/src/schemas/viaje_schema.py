from typing import Literal  # noqa: F401

from pydantic import BaseModel, Field  # noqa: F401


# ----------------------------------------------------------------- PRÁCTICA 2
class CreateViajeSchema(BaseModel):
    # TODO: lo que manda el cliente en POST /api/viajes/, con sus validaciones (422):
    #   - pasajero_id y metodo_pago_id: enteros
    #   - categoria: solo "economico", "confort" o "premium"   (pista: Literal)
    #   - origen y destino: texto, mínimo 2 caracteres
    #   - distancia_km: número mayor a 0 y hasta 200
    pass
