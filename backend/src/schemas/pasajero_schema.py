from pydantic import BaseModel, EmailStr, Field


class CreatePasajeroSchema(BaseModel):
    nombre: str = Field(min_length=2)
    email: EmailStr
    telefono: str = Field(min_length=8)
