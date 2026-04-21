import numpy as np

#Explosiones y Amor en Columnas
usuarios = np.array([
    [1, 0],  # Claiby
    [0.8, 0.2],  # Ramon
    [0.3, 0.7]   # Pedro
])

# Filas: [Explosiones, Amor]
# Columnas: Matrix, Titanic, Interstellar
peliculas = np.array([
    [0.9, 0.1, 0.8],  # Explosiones
    [0.1, 0.9, 0.2]   # Amor
])

predicciones = np.dot(usuarios, peliculas)

# 4. Mostramos los resultados
print("--- MATRIZ DE PREDICCIONES COMPLETA ---")
print("(Filas = Usuarios, Columnas = Películas)")
print(np.round(predicciones, 2))


prediccion_claiby_titanic = predicciones[0, 1]

print(f"Predicción de calificación de Claiby para Titanic: {prediccion_claiby_titanic:.2f}")

# Lógica simple de recomendación
if prediccion_claiby_titanic > 0.7:
    print("Decisión del sistema: RECOMENDAR la película.")
else:
    print("Decisión del sistema: NO RECOMENDAR la película.")
