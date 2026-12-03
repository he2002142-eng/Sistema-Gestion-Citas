from contextlib import asynccontextmanager
from datetime import date, time
import logging

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from database import Base, engine, get_db
from models import Cita
from schemas import CitaCreate, CitaUpdate, CitaResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Sistema de Gestión de Citas",
    description=(
        "API REST para registrar, consultar, actualizar y eliminar citas "
        "de cualquier tipo de servicio."
    ),
    version="1.0.0",
    contact={"name": "Equipo de desarrollo"},
    lifespan=lifespan,
)


@app.get("/", tags=["Inicio"])
def inicio():
    return {
        "mensaje": "Bienvenido a la API del Sistema de Gestión de Citas",
        "documentacion": "/docs",
        "version": "1.0.0",
    }


@app.get("/health", tags=["Inicio"])
def health():
    return {"estado": "correcto"}


@app.post(
    "/citas",
    response_model=CitaResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Citas"],
    summary="Registrar una nueva cita",
)
def crear_cita(datos: CitaCreate, db: Session = Depends(get_db)):
    try:
        cita = Cita(**datos.model_dump())
        db.add(cita)
        db.commit()
        db.refresh(cita)
        return cita
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error al crear una cita")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error interno al registrar la cita.",
        )


@app.get(
    "/citas",
    response_model=list[CitaResponse],
    tags=["Citas"],
    summary="Consultar todas las citas",
)
def listar_citas(db: Session = Depends(get_db)):
    try:
        return db.query(Cita).order_by(Cita.fecha, Cita.hora).all()
    except SQLAlchemyError:
        logger.exception("Error al consultar las citas")
        raise HTTPException(status_code=500, detail="No fue posible consultar las citas.")


@app.get(
    "/citas/{cita_id}",
    response_model=CitaResponse,
    tags=["Citas"],
    summary="Consultar una cita por ID",
)
def obtener_cita(cita_id: int, db: Session = Depends(get_db)):
    cita = db.query(Cita).filter(Cita.id == cita_id).first()
    if cita is None:
        raise HTTPException(status_code=404, detail="La cita solicitada no existe.")
    return cita


@app.put(
    "/citas/{cita_id}",
    response_model=CitaResponse,
    tags=["Citas"],
    summary="Actualizar una cita existente",
)
def actualizar_cita(cita_id: int, datos: CitaUpdate, db: Session = Depends(get_db)):
    cita = db.query(Cita).filter(Cita.id == cita_id).first()
    if cita is None:
        raise HTTPException(status_code=404, detail="La cita que intentas actualizar no existe.")

    cambios = datos.model_dump(exclude_unset=True)
    if not cambios:
        raise HTTPException(status_code=400, detail="Debes enviar al menos un campo para actualizar.")

    try:
        for campo, valor in cambios.items():
            setattr(cita, campo, valor)
        db.commit()
        db.refresh(cita)
        return cita
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error al actualizar una cita")
        raise HTTPException(status_code=500, detail="Ocurrió un error interno al actualizar la cita.")


@app.delete(
    "/citas/{cita_id}",
    tags=["Citas"],
    summary="Eliminar una cita",
)
def eliminar_cita(cita_id: int, db: Session = Depends(get_db)):
    cita = db.query(Cita).filter(Cita.id == cita_id).first()
    if cita is None:
        raise HTTPException(status_code=404, detail="La cita que intentas eliminar no existe.")

    try:
        db.delete(cita)
        db.commit()
        return {"mensaje": "La cita se eliminó correctamente.", "id": cita_id}
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error al eliminar una cita")
        raise HTTPException(status_code=500, detail="Ocurrió un error interno al eliminar la cita.")


@app.exception_handler(RequestValidationError)
async def error_validacion(request, exc):
    return JSONResponse(
        status_code=400,
        content={"detail": "Solicitud incorrecta: revisa los campos y formatos enviados."},
    )


@app.exception_handler(Exception)
async def error_no_controlado(request, exc):
    logger.exception("Error no controlado: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Error interno del servidor."},
    )
