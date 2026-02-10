from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import orden_servicio_schema
from app.services import orden_servicio_service

router = APIRouter(prefix="/ordenes-servicio", tags=["Órdenes de Servicio"])


@router.post("/", response_model=orden_servicio_schema.OrdenServicioOut)
def crear_orden(orden: orden_servicio_schema.OrdenServicioCreate, db: Session = Depends(get_db)):
    return orden_servicio_service.create_orden(db, orden)


@router.get("/", response_model=list[orden_servicio_schema.OrdenServicioOut])
def listar_ordenes(db: Session = Depends(get_db)):
    return orden_servicio_service.get_ordenes(db)


@router.get("/{orden_id}", response_model=orden_servicio_schema.OrdenServicioOut)
def obtener_orden(orden_id: int, db: Session = Depends(get_db)):
    orden = orden_servicio_service.get_orden(db, orden_id)
    if not orden:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    return orden


@router.put("/{orden_id}", response_model=orden_servicio_schema.OrdenServicioOut)
def actualizar_orden(orden_id: int, orden: orden_servicio_schema.OrdenServicioCreate, db: Session = Depends(get_db)):
    orden_actualizada = orden_servicio_service.update_orden(db, orden_id, orden)
    if not orden_actualizada:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    return orden_actualizada


@router.delete("/{orden_id}", response_model=orden_servicio_schema.OrdenServicioOut)
def eliminar_orden(orden_id: int, db: Session = Depends(get_db)):
    orden_eliminada = orden_servicio_service.delete_orden(db, orden_id)
    if not orden_eliminada:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    return orden_eliminada
