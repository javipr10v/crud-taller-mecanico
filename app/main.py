from fastapi import FastAPI
from app.database import engine
from app.models import cliente_model, vehiculo_model, orden_servicio_model
from app.routes import clientes, vehiculos, ordenes_servicio

cliente_model.Base.metadata.create_all(bind=engine)
vehiculo_model.Base.metadata.create_all(bind=engine)
orden_servicio_model.Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRUD Taller Mecánico")

app.include_router(clientes.router)
app.include_router(vehiculos.router)
app.include_router(ordenes_servicio.router)
