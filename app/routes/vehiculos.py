from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import vehiculo_schema
from app.services import vehiculo_service

router = APIRouter(prefix="/vehiculos", tags=["Vehículos"])


@router.post("/", response_model=vehiculo_schema.VehiculoOut)
def crear_vehiculo(vehiculo: vehiculo_schema.VehiculoCreate, db: Session = Depends(get_db)):
    return vehiculo_service.create_vehiculo(db, vehiculo)


@router.get("/", response_model=list[vehiculo_schema.VehiculoOut])
def listar_vehiculos(db: Session = Depends(get_db)):
    return vehiculo_service.get_vehiculos(db)


@router.get("/{vehiculo_id}", response_model=vehiculo_schema.VehiculoOut)
def obtener_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    vehiculo = vehiculo_service.get_vehiculo(db, vehiculo_id)
    if not vehiculo:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return vehiculo


@router.put("/{vehiculo_id}", response_model=vehiculo_schema.VehiculoOut)
def actualizar_vehiculo(vehiculo_id: int, vehiculo: vehiculo_schema.VehiculoCreate, db: Session = Depends(get_db)):
    vehiculo_actualizado = vehiculo_service.update_vehiculo(db, vehiculo_id, vehiculo)
    if not vehiculo_actualizado:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return vehiculo_actualizado


@router.delete("/{vehiculo_id}", response_model=vehiculo_schema.VehiculoOut)
def eliminar_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    vehiculo_eliminado = vehiculo_service.delete_vehiculo(db, vehiculo_id)
    if not vehiculo_eliminado:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return vehiculo_eliminado
