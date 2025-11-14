from fastapi import FastAPI
from database import Base, engine
from app.views.producto_view import router as productos_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(productos_router)
