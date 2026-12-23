r"""
EJERCICIO 09 · Listas
=====================

QUÉ VAS A APRENDER
- A guardar varios valores en una lista.
- A añadir, quitar y leer elementos.
- Funciones útiles: len, sum, min, max, sorted.

EXPLICACIÓN
Una lista es una colección ordenada de valores, entre corchetes:

    frutas = ["manzana", "pera", "uva"]
    frutas[0]            -> "manzana"   (la primera posición es la 0)
    frutas[-1]           -> "uva"       (la última)
    frutas[0:2]          -> ["manzana", "pera"]   ("slice": de la 0 a la 2, sin incluir la 2)
    len(frutas)          -> 3

    frutas.append("kiwi")          # añade al final
    frutas.insert(0, "fresa")      # añade en la posición 0
    frutas.remove("pera")          # quita ese elemento
    "uva" in frutas                -> True

Al contrario que los strings, las listas SÍ se modifican: append, insert y
remove cambian la propia lista y no hace falta reasignar.

Con listas de números:
    numeros = [4, 1, 7]
    sum(numeros) -> 12     min(numeros) -> 1     max(numeros) -> 7
    sorted(numeros)               -> [1, 4, 7]   (lista nueva ordenada)
    sorted(numeros, reverse=True) -> [7, 4, 1]

TU TAREA
Parte A · Lista de la compra (variable compra, ya creada abajo)
1. Añade "café" al final.
2. Añade "agua" al principio.
3. Quita "leche".
4. primero: el primer elemento de compra.  ultimo: el último.
5. n_productos: cuántos elementos tiene compra.

Parte B · Gastos de la semana (variable gastos, ya creada)
6. total: suma de gastos.   maximo y minimo: el mayor y el menor.
7. ordenados: gastos ordenados de menor a mayor.
8. tres_mayores: los tres gastos más altos, de mayor a menor.
9. Muestra compra y total.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/09_listas.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 9
- ¿Atascado?  python dojo.py pista 9
"""

# ---- DATOS (no los cambies) ----
compra = ["pan", "leche", "huevos"]
gastos = [12.5, 30, 7.25, 45, 3]

# ---- TU CÓDIGO AQUÍ ----

# PARTE A
# 1. Añade "café" al final.
compra.append("café")
# 2. Añade "agua" al principio.
compra.insert(0, "agua")
# 3. Quita "leche".
compra.remove("leche")
# 4. primero: el primer elemento de compra.  ultimo: el último.
primero = compra[0]
ultimo = compra[-1]
# 5. n_productos: cuántos elementos tiene compra.
n_productos = len(compra)

# PARTE B
# 6. total: suma de gastos. maximo y minimo: el mayor y el menor.
total = sum(gastos)
maximo = max(gastos)
minimo = min(gastos)
# 7. ordenados: gastos ordenados de menor a mayor.
ordenados = sorted(gastos)
# 8. tres_mayores: los tres gastos más altos, de mayor a menor.
tres_mayores = sorted(gastos, reverse=True)[0:3]
# 9. Muestra compra y total.
print(compra)
print(total)