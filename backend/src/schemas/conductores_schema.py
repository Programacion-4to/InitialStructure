from pydantic import BaseModel, Field  # noqa: F401


# ----------------------------------------------------------------- PRÁCTICA 1
class CreateConductoresSchema(BaseModel):
    # TODO: lo que manda el cliente en POST /api/conductores/, con sus validaciones (422):
    #   - nombre: texto, mínimo 2 caracteres
    #   - licencia: texto, entre 6 y 20 caracteres
    #   Mirá schemas/pasajero_schema.py
    pass
