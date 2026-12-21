r"""
EJERCICIO 10 · Repetir con el bucle for
=======================================

QUÉ VAS A APRENDER
- A recorrer una lista elemento a elemento.
- El patrón "acumulador" y el patrón "contador".
- enumerate(), para tener la posición además del valor.

EXPLICACIÓN
    precios = [10, 20, 30]
    for p in precios:
        print(p * 2)        # se ejecuta una vez por cada elemento: 20, 40, 60

En cada vuelta, la variable p toma el siguiente valor de la lista. El
bloque de dentro va sangrado, como en el if.

Patrón ACUMULADOR: empiezas en 0 y vas sumando en cada vuelta.
    total = 0
    for p in precios:
        total = total + p     # se puede abreviar:  total += p

Patrón CONTADOR: sumas 1 cuando se cumple algo.
    caros = 0
    for p in precios:
        if p > 15:
            caros += 1

Construir una lista nueva: empieza con una lista vacía [] y haz append.
    dobles = []
    for p in precios:
        dobles.append(p * 2)

enumerate() te da la posición y el valor a la vez:
    for i, p in enumerate(precios, start=1):
        print(f"Producto {i}: {p}")    # Producto 1: 10 ...

TU TAREA
Tienes las ventas de seis meses en ventas_mensuales.
1. total: la suma de las ventas, calculada CON UN BUCLE (sin usar sum()).
2. acumulado: lista con las ventas acumuladas mes a mes
   -> [100, 220, 310, 460, 590, 760]
3. meses_fuertes: cuántos meses tienen ventas mayores que 120.
4. Muestra una línea por mes con este formato:  Mes 1: 100
   (del Mes 1 al Mes 6)

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/10_bucle_for.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 10
- ¿Atascado?  python dojo.py pista 10
"""

# ---- DATOS (no los cambies) ----
ventas_mensuales = [100, 120, 90, 150, 130, 170]

# ---- TU CÓDIGO AQUÍ ----
total = 0
acumulado = []
meses_fuertes = 0
for venta in ventas_mensuales:
    total = total + venta
    acumulado.append(total)
    if venta > 120:
        meses_fuertes = meses_fuertes + 1
for mes, venta in enumerate(ventas_mensuales, start=1):
    print(f"Mes {mes}: {venta}")