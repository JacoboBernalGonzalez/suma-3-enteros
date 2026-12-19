# Suma de 3 enteros

Trabajo de Matemática Discreta (2º Ciencia de Datos) de **Jacobo Bernal** y **José Ramón Lahuerta**.

Dado un array de enteros y un entero objetivo, el programa busca 1, 2 o 3 enteros del array que sumen el objetivo. Solo se pueden importar `csv` y `time`.

## Cómo funciona

1. Quita los repetidos con un `set` y mira si el objetivo ya está en el array (1 entero).
2. Ordena los valores distintos sin comparar: recorriendo el rango si es pequeño, o con radix sort en base 256 si es grande.
3. Busca 2 enteros con dos punteros.
4. Busca 3 enteros fijando el primero y usando dos punteros para los otros dos, con podas y una búsqueda binaria.

Si un valor se usa dos o tres veces, se comprueba que aparezca esas veces en el array original.

**Complejidad:** O(n^2), contando a mano comparaciones, asignaciones y operaciones (detalle en [`analisis_complejidad.pdf`](analisis_complejidad.pdf)).

## Uso

```bash
python3 suma_3_enteros.py
```

Lee `array_aleatorio.csv` (línea 1: el objetivo, línea 2: el array) e imprime los enteros encontrados y el tiempo que tarda.
Para generar otro fichero de prueba: `python3 generador_array_aleatorio.py` (necesita `numpy`).

## Contenido

| Archivo | Qué es |
|---|---|
| `suma_3_enteros.py` | El programa |
| `generador_array_aleatorio.py` | Generador de arrays de prueba |
| `array_aleatorio.csv`, `datos/ejemplo_pequeno.csv` | Datos de ejemplo |
| `analisis_complejidad.pdf` | Análisis de la complejidad línea a línea |
| `presentacion/presentacion.pdf` | Presentación (Beamer) |
| `presentacion/latex/` | Código LaTeX de la presentación |
| `videos/video_algoritmo_paso_a_paso.mp4` | Vídeo que explica el algoritmo paso a paso |
| `videos/video_presentacion_25s.mp4` | Ejecución real del ejemplo, usada en la presentación |
