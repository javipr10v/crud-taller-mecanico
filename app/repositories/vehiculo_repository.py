from sqlalchemy.orm import Session
from app.models.vehiculo_model import Vehiculo


def create_vehiculo(db: Session, vehiculo):
    db_vehiculo = Vehiculo(**vehiculo.dict())
    db.add(db_vehiculo)
    db.commit()
    db.refresh(db_vehiculo)
    return db_vehiculo


def get_vehiculos(db: Session):
    return db.query(Vehiculo).all()


def get_vehiculo(db: Session, vehiculo_id: int):
    return db.query(Vehiculo).filter(Vehiculo.id == vehiculo_id).first()


def update_vehiculo(db: Session, vehiculo_id: int, vehiculo):
    db_vehiculo = get_vehiculo(db, vehiculo_id)
    if not db_vehiculo:
        return None
    for key, value in vehiculo.dict().items():
        setattr(db_vehiculo, key, value)
    db.commit()
    db.refresh(db_vehiculo)
    return db_vehiculo


def delete_vehiculo(db: Session, vehiculo_id: int):
    db_vehiculo = get_vehiculo(db, vehiculo_id)
    if not db_vehiculo:
        return None
    db.delete(db_vehiculo)
    db.commit()
    return db_vehiculo
