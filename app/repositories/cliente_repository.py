from sqlalchemy.orm import Session
from app.models.cliente_model import Cliente


def get_all(db: Session):
    return db.query(Cliente).all()


def get_by_id(db: Session, cliente_id: int):
    return db.query(Cliente).filter(Cliente.id == cliente_id).first()


def create(db: Session, cliente):
    db_cliente = Cliente(**cliente.dict())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente


def update(db: Session, cliente_id: int, cliente):
    db_cliente = get_by_id(db, cliente_id)
    if not db_cliente:
        return None
    for key, value in cliente.dict().items():
        setattr(db_cliente, key, value)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente


def delete(db: Session, cliente_id: int):
    db_cliente = get_by_id(db, cliente_id)
    if not db_cliente:
        return None
    db.delete(db_cliente)
    db.commit()
    return db_cliente
