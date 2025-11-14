from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.controllers import producto_controller
from database import SessionLocal

router = APIRouter(prefix="/api/productos")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def crear(nombre: str, precio: float, db: Session = Depends(get_db)):
    return producto_controller.crear_producto(db, nombre, precio)

@router.put("/{id}")
def actualizar(id: int, precio: float, db: Session = Depends(get_db)):
    return producto_controller.actualizar_precio(db, id, precio)

@router.get("/")
def listar(db: Session = Depends(get_db)):
    return producto_controller.listar_productos(db)
