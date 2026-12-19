import numpy as np
import csv

# Solicitar parámetros
entero_min = int(input("Introduce el entero mínimo: "))
entero_max = int(input("Introduce el entero máximo: "))
N = int(input("Introduce el número de enteros: "))

# Comprobar parámetros
if entero_min > entero_max:
    raise ValueError("El entero mínimo debe ser menor o igual que el máximo.")

if N <= 0:
    raise ValueError("El número de enteros debe ser positivo.")

# Generar el primer entero aleatorio
limite = 2 * (entero_max - entero_min)
primero = np.random.randint(-limite, limite + 1)

# Generar array de N enteros aleatorios
array = np.random.randint(entero_min, entero_max + 1, size=N)

# Guardar en CSV
with open("array_aleatorio.csv", "w", newline="") as archivo:
    writer = csv.writer(archivo)
    writer.writerow([primero])
    writer.writerow(array)

print("Archivo 'array_aleatorio.csv' generado correctamente.")
