#librerias
import csv
import time

def ordenar_distintos(distintos, n):
    minimo, maximo = min(distintos), max(distintos)
    if maximo - minimo + 1 <= 4 * n: #para ver el rango  y ver como lo ordenamos
        return [v for v in range(minimo, maximo + 1) if v in distintos] #esto es para ver si los numeros estan directamente en el conjunto

#radix sort en base 256
    numeros = [x - minimo for x in distintos]
    mayor = max(numeros)
    divisor = 1
    while mayor // divisor > 0:
        cubetas = [[] for _ in range(256)]
        for x in numeros:
            cubetas[(x // divisor) % 256].append(x)
        numeros = [x for cubeta in cubetas for x in cubeta]
        divisor *= 256
    return [x + minimo for x in numeros]


#contar cuantas vecesa aparece un valor en el array solo si hace falta (si en buscar 2 o 3 enteros aparece una suma de los mismos numeros)
def copias(valor, array, veces):
    if not veces:
        for x in array:
            veces[x] = veces.get(x, 0) + 1
    return veces[valor]


def buscar_2_enteros(valores, objetivo, array, veces):
    i, j = 0, len(valores) - 1
    while i <= j:
        suma = valores[i] + valores[j]
        if suma < objetivo:
            i += 1
        elif suma > objetivo:
            j -= 1
#si el objetiv es la suma del midmo numero, tenemos que comprobar que aparece 2 veces en el array
        else:
            if i < j or copias(valores[i], array, veces) >= 2:
                return [valores[i], valores[j]]
            return None
    return None


#fija un valor y aplica lo mismo que en buscar 2 enteros
def buscar_3_enteros(valores, objetivo, array, veces):
    total = len(valores)
    mayor = valores[-1]
    for i in range(total):
        a = valores[i]
        if 3 * a > objetivo:          #si el fijado es menor que fijado*3 pasa al sig
            break
        resto = objetivo - a
        if 2 * mayor < resto:         #ni con el mayor dos veces llegamos
            continue

        izq, der = i, total - 1
        while izq < der:
            medio = (izq + der + 1) // 2
            if valores[medio] <= resto - a:
                izq = medio
            else:
                der = medio - 1

        j, k = i, izq
        while j <= k:
            suma = valores[j] + valores[k]
            if suma < resto:
                j += 1
            elif suma > resto:
                k -= 1
            else:
                b, c = valores[j], valores[k]
                if i < j < k:
                    return [a, b, c]
                if i == j == k:
                    if copias(a, array, veces) >= 3:
                        return [a, b, c]
                elif copias(b if i == j else c, array, veces) >= 2:
                    return [a, b, c]
                j += 1
                k -= 1
    return None


#leer csv
with open("array_aleatorio.csv", newline="") as archivo:
    filas = [fila for fila in csv.reader(archivo) if fila]
objetivo = int(filas[0][0])
array = [int(x) for x in filas[1]]

#algoritmo
inicio = time.time()

distintos = set(array)
if objetivo in distintos:
    solucion = [objetivo]
else:
    valores = ordenar_distintos(distintos, len(array))
    veces = {}
    solucion = buscar_2_enteros(valores, objetivo, array, veces)
    if solucion is None:
        solucion = buscar_3_enteros(valores, objetivo, array, veces)

fin = time.time()

#salida
if solucion:
    print(*solucion)
else:
    print("No existen 1, 2,o 3 enteros en el array que sumen el entero objetivo!")
print(f"El tiempo de ejecución del algoritmo ha sido de {fin - inicio} segundos.")
