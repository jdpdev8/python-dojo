r"""
EJERCICIO 19 · Archivos CSV y módulos
=====================================

QUÉ VAS A APRENDER
- A importar módulos de la librería estándar de Python (import).
- A leer y escribir CSV con el módulo csv.
- A agrupar datos por una columna (como una tabla dinámica de Excel).

EXPLICACIÓN
Python trae "de serie" muchos módulos (la librería estándar). Se cargan
con import al principio del archivo:

    import csv
    import math
    math.sqrt(16)   -> 4.0

Leer un CSV como lista de diccionarios (una fila = un diccionario):
    import csv
    with open("datos/ventas.csv", encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            print(fila["region"], fila["unidades"])

¡Todo lo que lee csv es TEXTO! fila["unidades"] es "12", no 12.
Convierte con int() o float() antes de operar.

Escribir un CSV:
    with open("salida/x.csv", "w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["region", "total"])     # cabecera
        escritor.writerow(["Norte", 1500.0])

newline="" evita que en Windows aparezcan líneas en blanco entre filas.

Agrupar y sumar por una columna (como una tabla dinámica):
    totales = {}
    for fila in filas:
        clave = fila["region"]
        totales[clave] = totales.get(clave, 0) + importe

Ordenar un diccionario por su valor, de mayor a menor:
    sorted(totales.items(), key=lambda par: par[1], reverse=True)
    (lambda es una mini función de una línea: "dado un par, usa su valor")

TU TAREA
Trabaja con datos/ventas.csv (columnas: fecha, region, producto, unidades, precio).
1. leer_ventas(ruta): devuelve una lista de diccionarios, uno por fila, con
   unidades convertido a int y precio a float.
2. total_por_region(ventas): recibe la lista anterior y devuelve un
   diccionario region -> importe total (unidades * precio), redondeado a 2
   decimales.
3. guardar_ranking(totales, ruta): escribe un CSV con la cabecera
   region,total y una fila por región, ordenadas de mayor a menor total.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/19_csv.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 19
- ¿Atascado?  python dojo.py pista 19
"""

import csv  # ya lo tienes importado

# ---- TU CÓDIGO AQUÍ ----


def leer_ventas(ruta):
    pass


def total_por_region(ventas):
    pass


def guardar_ranking(totales, ruta):
    pass


# Pruebas para ti:
ventas = leer_ventas("datos/ventas.csv")
print(ventas)
if ventas:
    totales = total_por_region(ventas)
    print(totales)
    if totales:
        guardar_ranking(totales, "salida/ranking_regiones.csv")
