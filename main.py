from fastapi import FastAPI
from app.database import engine
from app.models import cliente_model
from app.routes import cliente_routes

cliente_model.Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRUD Taller Mecánico")

app.include_router(cliente_routes.router)
