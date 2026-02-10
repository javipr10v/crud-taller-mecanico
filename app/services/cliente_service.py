from sqlalchemy.orm import Session
from app.repositories import cliente_repository


def get_clientes(db: Session):
    return cliente_repository.get_all(db)


def get_cliente(db: Session, cliente_id: int):
    return cliente_repository.get_by_id(db, cliente_id)


def create_cliente(db: Session, cliente):
    return cliente_repository.create(db, cliente)


def update_cliente(db: Session, cliente_id: int, cliente):
    return cliente_repository.update(db, cliente_id, cliente)


def delete_cliente(db: Session, cliente_id: int):
    return cliente_repository.delete(db, cliente_id)
