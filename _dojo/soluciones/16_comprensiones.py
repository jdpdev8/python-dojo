r"""
EJERCICIO 16 · Funciones con listas y list comprehensions
=========================================================

QUÉ VAS A APRENDER
- A escribir funciones que reciben y devuelven listas.
- Las "list comprehensions": crear listas en una sola línea.
- A tratar el caso de la lista vacía.

EXPLICACIÓN
Este bucle, que crea una lista nueva:
    dobles = []
    for x in numeros:
        dobles.append(x * 2)

se puede escribir en una línea con una list comprehension:
    dobles = [x * 2 for x in numeros]

Y con un filtro:
    positivos = [x for x in numeros if x > 0]

Se lee casi como en castellano: "x por 2, para cada x en numeros".
Las dos formas hacen lo mismo; usa la que te resulte más clara.

Ojo con las listas vacías: sum([]) es 0 y len([]) es 0, así que dividir
sum / len con una lista vacía da ZeroDivisionError. Compruébalo antes:
    if len(numeros) == 0:      # o simplemente:  if not numeros:
        return None

TU TAREA
1. media(numeros): devuelve la media; si la lista está vacía, devuelve None.
2. filtrar_mayores(numeros, umbral): devuelve una lista con los números
   estrictamente mayores que umbral (usa una list comprehension).
3. aplicar_iva(precios, iva=0.21): devuelve una lista con cada precio con
   IVA, redondeado a 2 decimales.   aplicar_iva([100, 10]) -> [121.0, 12.1]
4. cuadrados_pares(n): devuelve los cuadrados de los números PARES entre 1 y n
   (ambos incluidos).   cuadrados_pares(6) -> [4, 16, 36]
5. crecimientos(serie): devuelve la lista de crecimientos de cada periodo
   frente al anterior, redondeados a 3 decimales. Tiene un elemento menos
   que la serie.   crecimientos([100, 110, 99]) -> [0.1, -0.1]
   (Pista: recorre las posiciones con range(1, len(serie)).)

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/16_comprensiones.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 16
- ¿Atascado?  python dojo.py pista 16
"""

# ---- TU CÓDIGO AQUÍ ----
def media(numeros):
    if not numeros:
        return None
    return sum(numeros) / len(numeros)


def filtrar_mayores(numeros, umbral):
    return [x for x in numeros if x > umbral]


def aplicar_iva(precios, iva=0.21):
    return [round(p * (1 + iva), 2) for p in precios]


def cuadrados_pares(n):
    return [x ** 2 for x in range(1, n + 1) if x % 2 == 0]


def crecimientos(serie):
    return [round(serie[i] / serie[i - 1] - 1, 3) for i in range(1, len(serie))]


# Pruebas para ti:
print(media([4, 8, 6]))
print(filtrar_mayores([5, 12, 8, 20], 8))
print(aplicar_iva([100, 10]))
print(cuadrados_pares(6))
print(crecimientos([100, 110, 99]))
