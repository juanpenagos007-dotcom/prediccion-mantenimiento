"""API para estimar costos de mantenimiento vehicular."""

from contextlib import asynccontextmanager
import math
from pathlib import Path
from typing import Annotated

import joblib
import pandas as pd
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field


RUTA_MODELO = Path(__file__).resolve().parent / "modelo_mantenimiento.pkl"


class SolicitudPrediccion(BaseModel):
    """Datos necesarios para estimar el costo de mantenimiento."""

    kilometraje: Annotated[
        float,
        Field(ge=0, allow_inf_nan=False, description="Kilometraje del vehículo"),
    ]


@asynccontextmanager
async def ciclo_vida(app: FastAPI):
    # El modelo se carga una vez al iniciar la aplicación.
    app.state.modelo = joblib.load(RUTA_MODELO)
    yield


app = FastAPI(
    title="API de predicción de mantenimiento vehicular",
    description="Estima el costo de mantenimiento según el kilometraje del vehículo.",
    version="1.0.0",
    lifespan=ciclo_vida,
)


@app.exception_handler(RequestValidationError)
async def error_validacion(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Devuelve 422 incluso si la entrada contiene NaN o infinito."""
    errores = []
    for error in exc.errors():
        error_limpio = dict(error)
        entrada = error_limpio.get("input")
        if isinstance(entrada, float) and not math.isfinite(entrada):
            error_limpio["input"] = str(entrada)
        errores.append(error_limpio)
    return JSONResponse(status_code=422, content={"detail": errores})


@app.get("/")
def inicio() -> dict[str, str]:
    """Confirma que la API está disponible."""
    return {"mensaje": "La API de predicción de mantenimiento vehicular está funcionando correctamente."}


@app.post("/predecir")
def predecir(
    solicitud: SolicitudPrediccion,
    request: Request,
) -> dict[str, float]:
    """Predice el costo en COP a partir del kilometraje recibido."""
    kilometros_en_miles = solicitud.kilometraje / 1000
    datos = pd.DataFrame({"kilometros": [kilometros_en_miles]})
    prediccion_en_miles_cop = request.app.state.modelo.predict(datos)[0]
    costo_estimado_cop = round(float(prediccion_en_miles_cop) * 1000, 2)

    return {
        "kilometraje": solicitud.kilometraje,
        "costo_estimado_cop": costo_estimado_cop,
    }
