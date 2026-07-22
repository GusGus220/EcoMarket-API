from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.database import Base, engine
from app.api.routes import router
from app.infrastructure import schemas
import uvicorn
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EcoMarket Automation API - UTP Final Project",
    version="2.0.0"
)

templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
def leer_interfaz(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")


app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    # Lee el puerto del sistema o usa 8000 por defecto
    port = int(os.environ.get("PORT", 8000))
    # Desactiva el reload si estás en un entorno de producción
    is_dev = os.environ.get("ENVIRONMENT") != "production"

    # Usar http://localhost:8000 para entrar a la webapp y http://localhost:8000/docs para entrar a la documentación de la API
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=is_dev)
