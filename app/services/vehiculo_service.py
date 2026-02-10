from sqlalchemy.orm import Session
from app.repositories import vehiculo_repository


def create_vehiculo(db: Session, vehiculo):
    return vehiculo_repository.create_vehiculo(db, vehiculo)


def get_vehiculos(db: Session):
    return vehiculo_repository.get_vehiculos(db)


def get_vehiculo(db: Session, vehiculo_id: int):
    return vehiculo_repository.get_vehiculo(db, vehiculo_id)


def update_vehiculo(db: Session, vehiculo_id: int, vehiculo):
    return vehiculo_repository.update_vehiculo(db, vehiculo_id, vehiculo)


def delete_vehiculo(db: Session, vehiculo_id: int):
    return vehiculo_repository.delete_vehiculo(db, vehiculo_id)
