from sqlalchemy.orm import Session
from app.models.orden_servicio_model import OrdenServicio


def create_orden(db: Session, orden):
    db_orden = OrdenServicio(**orden.dict())
    db.add(db_orden)
    db.commit()
    db.refresh(db_orden)
    return db_orden


def get_ordenes(db: Session):
    return db.query(OrdenServicio).all()


def get_orden(db: Session, orden_id: int):
    return db.query(OrdenServicio).filter(OrdenServicio.id == orden_id).first()


def update_orden(db: Session, orden_id: int, orden):
    db_orden = get_orden(db, orden_id)
    if not db_orden:
        return None
    for key, value in orden.dict().items():
        setattr(db_orden, key, value)
    db.commit()
    db.refresh(db_orden)
    return db_orden


def delete_orden(db: Session, orden_id: int):
    db_orden = get_orden(db, orden_id)
    if not db_orden:
        return None
    db.delete(db_orden)
    db.commit()
    return db_orden
