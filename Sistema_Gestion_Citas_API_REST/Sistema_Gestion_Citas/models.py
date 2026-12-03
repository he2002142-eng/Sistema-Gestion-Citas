from sqlalchemy import Column, Integer, String, Date, Time, Text
from database import Base


class Cita(Base):
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True, index=True)
    nombre_cliente = Column(String(100), nullable=False)
    telefono = Column(String(20), nullable=False)
    correo = Column(String(120), nullable=True)
    servicio = Column(String(100), nullable=False)
    fecha = Column(Date, nullable=False, index=True)
    hora = Column(Time, nullable=False)
    descripcion = Column(Text, nullable=True)
