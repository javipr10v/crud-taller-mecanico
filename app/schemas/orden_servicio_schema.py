from pydantic import BaseModel
from datetime import date


class OrdenServicioBase(BaseModel):
    descripcion: str
    estado: str
    fecha: date
    vehiculo_id: int


class OrdenServicioCreate(OrdenServicioBase):
    pass


class OrdenServicioOut(OrdenServicioBase):
    id: int

    class Config:
        from_attributes = True
