from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from datetime import date
from app.database import Base


class OrdenServicio(Base):
    __tablename__ = "ordenes_servicio"

    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String, nullable=False)
    estado = Column(String, default="Pendiente")
    fecha = Column(Date, default=date.today)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"))

    vehiculo = relationship("Vehiculo", back_populates="ordenes")
