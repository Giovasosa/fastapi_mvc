# FastAPI MVC – Proyecto CRUD con SQLite

Este proyecto fue desarrollado utilizando FastAPI implementando el patrón de arquitectura MVC (Modelo – Vista – Controlador).  
El objetivo principal es demostrar el flujo completo entre los componentes del sistema mediante un CRUD básico de productos almacenados en una base de datos SQLite.

---

## 📁 Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

fastapi_mvc/
│
├── main.py               → Punto de entrada de la aplicación
├── database.py           → Configuración de la base de datos SQLite
│
└── app/
    ├── models/           → Modelos de datos (capa M del MVC)
    │   └── producto_model.py
    │
    ├── controllers/      → Lógica de negocio (capa C del MVC)
    │   └── producto_controller.py
    │
    └── views/            → Endpoints / rutas de API (capa V del MVC)
        └── producto_view.py

---

## 🚀 Cómo ejecutar el proyecto

### 1. Instalar dependencias

En Windows o cualquier sistema compatible:

pip install fastapi uvicorn sqlalchemy

Si usás Python 3.14:

py -m pip install fastapi uvicorn sqlalchemy

---

### 2. Ejecutar el servidor

py -m uvicorn main:app

Una vez ejecutado, la API estará disponible en:

http://127.0.0.1:8000

Documentación interactiva (Swagger):

http://127.0.0.1:8000/docs

---

## 🛠 Tecnologías utilizadas

- Python 3
- FastAPI
- SQLAlchemy
- Uvicorn
- SQLite
- Swagger UI (para pruebas)

---

## 📌 Endpoints principales

### 1. Crear un producto  
**POST** `/api/productos/?nombre=...&precio=...`

### 2. Actualizar el precio de un producto  
**PUT** `/api/productos/{id}?precio=...`

### 3. Listar todos los productos  
**GET** `/api/productos/`

---

## 🗂 Explicación del funcionamiento MVC

1. **Vista (View)**  
   El usuario interactúa con los endpoints definidos en `producto_view.py`.

2. **Controlador (Controller)**  
   Las vistas delegan la lógica a `producto_controller.py`, donde se realizan las acciones correspondientes (crear, actualizar, consultar).

3. **Modelo (Model)**  
   Los controladores trabajan sobre los modelos (como `producto_model.py`), que representan tablas de la base de datos gestionadas por SQLAlchemy.

4. **Base de datos**  
   Toda la información queda almacenada en SQLite mediante el archivo `productos.db`.

---

## 📷 Evidencias requeridas (para presentación o entrega)

1. **Consola con Uvicorn ejecutando el servidor**
2. **POST Creación de producto usando mi nombre**
3. **PUT Actualización del precio del producto**
4. **GET Listado mostrando el producto con el precio actualizado**

Con estas capturas se demuestra el correcto funcionamiento del CRUD y la unión entre las capas del patrón MVC.

---

## 👨‍💻 Autor

- Giovanni Sosa

---

## ✔ Estado del proyecto

Proyecto completamente funcional, probado, documentado y listo para presentación académica.
