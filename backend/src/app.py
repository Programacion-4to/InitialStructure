from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

import src.db.models  # noqa: F401  (registra todos los models)
from src.db.connection import engine
from src.middlewares.error_middleware import app_error_handler, errores_inesperados, not_implemented_handler
from src.routers import conductores_router, pasajero_router, tarifa_router, viaje_router
from src.utils.errors import AppError


def chequear_base():
    """Avisa en la consola si no se puede conectar o si faltan las tablas."""
    try:
        with engine.connect() as conexion:
            conexion.execute(text("SELECT 1 FROM viajes LIMIT 1"))
        print(f"Base de datos OK: {engine.url.database}")
    except Exception as error:  # noqa: BLE001
        print("\n" + "=" * 72)
        print("PROBLEMA CON LA BASE DE DATOS")
        print(f"  {type(error).__name__}: {str(error).splitlines()[0]}")
        print("  1. ¿Está corriendo PostgreSQL y el usuario/contraseña de backend/.env es correcto?")
        print("  2. ¿Creaste la base en pgAdmin con el mismo nombre que en DATABASE_URL?")
        print("  3. ¿Ejecutaste backend/src/db/tables.sql en el Query Tool de esa base?")
        print("=" * 72 + "\n")


@asynccontextmanager
async def lifespan(app: FastAPI):
    chequear_base()
    yield


app = FastAPI(title="UBER - Práctica para el examen", lifespan=lifespan)

app.add_exception_handler(AppError, app_error_handler)
app.add_exception_handler(NotImplementedError, not_implemented_handler)
app.middleware("http")(errores_inesperados)

# El frontend corre en otro puerto (3000), por eso hay que habilitar CORS.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pasajero_router.router, prefix="/api")
app.include_router(conductores_router.router, prefix="/api")
app.include_router(tarifa_router.router, prefix="/api")
app.include_router(viaje_router.router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
