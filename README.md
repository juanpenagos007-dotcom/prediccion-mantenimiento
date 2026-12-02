# Predicción de costos de mantenimiento vehicular

API REST desarrollada con FastAPI y Machine Learning para estimar el costo de mantenimiento de un vehículo a partir de su kilometraje, utilizando un modelo de regresión lineal simple.

## Objetivo

Implementar un modelo predictivo de aprendizaje supervisado, serializarlo mediante Joblib e integrarlo en una API REST que permita realizar predicciones de manera sencilla.

## Tecnologías utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- FastAPI
- Pydantic
- Uvicorn
- Git y GitHub
- Render (plataforma de despliegue prevista)

## Modelo de Machine Learning

El modelo utiliza regresión lineal simple para identificar la relación entre el kilometraje de un vehículo y su costo estimado de mantenimiento.

### Variables

- Variable independiente (X): kilometraje del vehículo.
- Variable dependiente (Y): costo de mantenimiento en pesos colombianos.

### Datos de entrenamiento

| Kilometraje (miles de km) | Costo (miles de COP) |
|---:|---:|
| 10 | 150 |
| 20 | 190 |
| 30 | 220 |
| 40 | 270 |
| 50 | 300 |
| 60 | 340 |
| 70 | 380 |
| 80 | 420 |

### Resultados del entrenamiento

| Métrica | Resultado |
|---|---:|
| Pendiente | 3,85 |
| Intercepto | 110,71 |
| Coeficiente de determinación (R²) | 0,9986 |
| Error absoluto medio (MAE) | 2,62 miles de COP |

El modelo fue serializado en el archivo `modelo_mantenimiento.pkl` para reutilizarlo sin necesidad de entrenarlo en cada solicitud.

Los resultados corresponden a los datos del ejercicio académico. Las predicciones fuera del rango de entrenamiento son extrapolaciones y no garantizan costos reales de mantenimiento.

## Estructura del proyecto

```
prediccion-mantenimiento/
├── entrenar.py
├── main.py
├── modelo_mantenimiento.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

- `entrenar.py`: entrenamiento, evaluación, visualización y serialización del modelo.
- `main.py`: implementación de la API REST.
- `modelo_mantenimiento.pkl`: modelo predictivo entrenado.
- `requirements.txt`: dependencias del proyecto.
- `README.md`: documentación del proyecto.
- `.gitignore`: exclusión de archivos innecesarios del repositorio.

## Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/juanpenagos007-dotcom/prediccion-mantenimiento.git
cd prediccion-mantenimiento
```

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

Activar el entorno virtual en Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Entrenar el modelo (opcional)

```bash
python entrenar.py
```

El modelo entrenado ya está incluido en el repositorio.

### 5. Ejecutar la API

```bash
python -m uvicorn main:app --reload
```

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Verificar el funcionamiento de la API. |
| POST | `/predecir` | Estimar el costo de mantenimiento. |

### Ejemplo de solicitud

POST `/predecir`

```json
{
  "kilometraje": 100000
}
```

### Ejemplo de respuesta

```json
{
  "kilometraje": 100000,
  "costo_estimado_cop": 495238.1
}
```

La API recibe el kilometraje en kilómetros y devuelve el costo estimado en pesos colombianos (COP).

## Validaciones

La API valida que el kilometraje sea numérico, finito y mayor o igual a cero. Las solicitudes que no cumplen las validaciones reciben un código HTTP 422.

## Documentación interactiva

FastAPI proporciona documentación automática mediante Swagger UI y ReDoc.

- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Pruebas realizadas

| Kilometraje | Resultado | Estado |
|---|---|---|
| 100.000 km | $495.238,10 COP | Aprobado |
| 0 km | $110.714,29 COP | Aprobado |
| Kilometraje negativo | Error de validación | Aprobado |

## Metodología de desarrollo

Se utilizó Git Flow como estrategia de control de versiones y colaboración.

- `main`: rama principal de versiones estables.
- `develop`: rama de integración.
- `feature/model-training`: entrenamiento y serialización del modelo.
- `feature/prediction-api`: desarrollo de la API REST.
- `release/1.0.0`: preparación de la primera versión estable.

Las funcionalidades fueron integradas mediante Pull Requests en GitHub.


## Despliegue en producción

La API se encuentra desplegada exitosamente en Render utilizando Python 3.14.8 y Uvicorn.

- **API REST:** https://prediccion-mantenimiento-n41l.onrender.com
- **Swagger UI:** https://prediccion-mantenimiento-n41l.onrender.com/docs
- **ReDoc:** https://prediccion-mantenimiento-n41l.onrender.com/redoc

### Pruebas en producción

| Kilometraje | Resultado | Estado |
|---|---|---|
| 100.000 km | $495.238,10 COP | Aprobado |
| 0 km | $110.714,29 COP | Aprobado |
| -1.000 km | HTTP 422 - Error de validación | Aprobado |

Las pruebas en producción obtuvieron los mismos resultados que las pruebas realizadas en el entorno local.

El servicio utiliza una instancia gratuita de Render, por lo que la primera solicitud después de un período de inactividad puede tardar más de lo habitual.

## Equipo de desarrollo

- **Juan Esteban Benítez Penagos:** entrenamiento, evaluación y serialización del modelo de Machine Learning.
- **Yonier Alejandro Viveros Toro:** desarrollo e integración de la API REST con FastAPI.

## Contexto académico

- Institución: SENA.
- Programa: Análisis y Desarrollo de Software (ADSO).
- Ficha: 3228140.
- Área: Machine Learning.
- Actividad: Regresión lineal e implementación de una API de predicción.

## Versión

1.0.0