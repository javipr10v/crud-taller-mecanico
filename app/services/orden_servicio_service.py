from sqlalchemy.orm import Session
from app.repositories import orden_servicio_repository


def create_orden(db: Session, orden):
    return orden_servicio_repository.create_orden(db, orden)


def get_ordenes(db: Session):
    return orden_servicio_repository.get_ordenes(db)


def get_orden(db: Session, orden_id: int):
    return orden_servicio_repository.get_orden(db, orden_id)


def update_orden(db: Session, orden_id: int, orden):
    return orden_servicio_repository.update_orden(db, orden_id, orden)


def delete_orden(db: Session, orden_id: int):
    return orden_servicio_repository.delete_orden(db, orden_id)
