from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import cliente_schema
from app.services import cliente_service

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post("/", response_model=cliente_schema.ClienteOut)
def crear_cliente(cliente: cliente_schema.ClienteCreate, db: Session = Depends(get_db)):
    return cliente_service.create_cliente(db, cliente)


@router.get("/", response_model=list[cliente_schema.ClienteOut])
def listar_clientes(db: Session = Depends(get_db)):
    return cliente_service.get_clientes(db)


@router.get("/{cliente_id}", response_model=cliente_schema.ClienteOut)
def obtener_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = cliente_service.get_cliente(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente


@router.put("/{cliente_id}", response_model=cliente_schema.ClienteOut)
def actualizar_cliente(cliente_id: int, cliente: cliente_schema.ClienteCreate, db: Session = Depends(get_db)):
    cliente_actualizado = cliente_service.update_cliente(db, cliente_id, cliente)
    if not cliente_actualizado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente_actualizado


@router.delete("/{cliente_id}", response_model=cliente_schema.ClienteOut)
def eliminar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente_eliminado = cliente_service.delete_cliente(db, cliente_id)
    if not cliente_eliminado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente_eliminado
