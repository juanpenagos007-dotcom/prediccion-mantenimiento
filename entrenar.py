# Librerías necesarias para el manejo de datos, gráficas y Machine Learning
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error


# 1. Crear los datos históricos de mantenimiento vehicular.
# Los kilómetros y los costos están expresados en miles.
datos = {
    "kilometros": [10, 20, 30, 40, 50, 60, 70, 80],
    "costo": [150, 190, 220, 270, 300, 340, 380, 420]
}

# Convertir los datos en una tabla para facilitar su manejo.
df = pd.DataFrame(datos)

print("DATOS HISTÓRICOS")
print(df)


# 2. Definir las variables del modelo.
# X: variable independiente (kilómetros recorridos).
# y: variable dependiente (costo de mantenimiento).
X = df[["kilometros"]]
y = df["costo"]


# 3. Crear y entrenar el modelo de regresión lineal.
# El modelo aprende la relación entre el kilometraje y el costo.
modelo = LinearRegression()
modelo.fit(X, y)


# 4. Obtener la pendiente y el intercepto de la recta.
# Estos valores permiten construir la ecuación Y = b + mX.
m = modelo.coef_[0]
b = modelo.intercept_

print("\nRESULTADOS")
print("Pendiente:", round(m, 2))
print("Intercepto:", round(b, 2))
print(f"Ecuación: Y = {b:.2f} + {m:.2f}X")


# 5. Evaluar el modelo utilizando los datos históricos.
predicciones = modelo.predict(X)

# R² indica qué tan bien se ajusta el modelo a los datos.
r2 = r2_score(y, predicciones)

# MAE calcula el error absoluto promedio de las predicciones.
mae = mean_absolute_error(y, predicciones)

print("R²:", round(r2, 4))
print("MAE:", round(mae, 2), "miles de COP")


# 6. Realizar una predicción para 100.000 kilómetros.
# Se utiliza 100 porque el modelo trabaja con miles de kilómetros.
nuevo_dato = pd.DataFrame({
    "kilometros": [100]
})

prediccion = modelo.predict(nuevo_dato)

print("\nPREDICCIÓN")
print(
    "Costo para 100.000 km:",
    round(prediccion[0], 2),
    "miles de COP"
)


# 7. Guardar el modelo entrenado en un archivo .pkl.
# Esto permite utilizarlo desde la API sin volver a entrenarlo.
ruta_modelo = Path(__file__).resolve().parent / "modelo_mantenimiento.pkl"

joblib.dump(modelo, ruta_modelo)

print("\nMODELO GUARDADO CORRECTAMENTE")
print("Archivo:", ruta_modelo.name)


# 8. Graficar los resultados del modelo.

# Puntos azules: datos históricos de mantenimiento.
plt.scatter(
    X["kilometros"], y,
    label="Datos reales"
)

# Línea roja: recta calculada por la regresión lineal.
plt.plot(
    X["kilometros"], predicciones,
    color="red",
    label="Regresión lineal"
)

# Punto verde: costo estimado para 100.000 kilómetros.
plt.scatter(
    100, prediccion[0],
    color="green",
    label="Predicción 100.000 km"
)

# Configurar los títulos, etiquetas y presentación de la gráfica.
plt.xlabel("Kilómetros recorridos (miles)")
plt.ylabel("Costo mantenimiento (miles COP)")
plt.title("Regresión lineal: costo de mantenimiento")
plt.legend()
plt.grid()
plt.tight_layout()

# Mostrar la gráfica.
plt.show()
