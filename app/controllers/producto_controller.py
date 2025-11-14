from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.producto_model import Producto

def crear_producto(db: Session, nombre: str, precio: float):
    nuevo = Producto(nombre=nombre, precio=precio)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def actualizar_precio(db: Session, id: int, nuevo_precio: float):
    prod = db.query(Producto).filter(Producto.id == id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    prod.precio = nuevo_precio
    db.commit()
    return {
    "id": prod.id,
    "nombre": prod.nombre,
    "precio": prod.precio
    }


def listar_productos(db: Session):
    return db.query(Producto).all()
