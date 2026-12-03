from datetime import date, time
from pydantic import BaseModel, ConfigDict, Field, EmailStr


class CitaBase(BaseModel):
    nombre_cliente: str = Field(..., min_length=2, max_length=100, examples=["Juan Pérez"])
    telefono: str = Field(..., min_length=7, max_length=20, examples=["9991234567"])
    correo: EmailStr | None = Field(default=None, examples=["juan@email.com"])
    servicio: str = Field(..., min_length=2, max_length=100, examples=["Asesoría"])
    fecha: date = Field(..., examples=["2026-12-10"])
    hora: time = Field(..., examples=["10:30:00"])
    descripcion: str | None = Field(default=None, max_length=500)


class CitaCreate(CitaBase):
    pass


class CitaUpdate(BaseModel):
    nombre_cliente: str | None = Field(default=None, min_length=2, max_length=100)
    telefono: str | None = Field(default=None, min_length=7, max_length=20)
    correo: EmailStr | None = None
    servicio: str | None = Field(default=None, min_length=2, max_length=100)
    fecha: date | None = None
    hora: time | None = None
    descripcion: str | None = Field(default=None, max_length=500)


class CitaResponse(CitaBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
