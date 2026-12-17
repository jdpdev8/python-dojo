r"""
EJERCICIO 17 · Errores y excepciones: try / except / raise
==========================================================

QUÉ VAS A APRENDER
- A leer un mensaje de error de Python.
- A capturar errores con try / except para que el programa no se rompa.
- A lanzar tus propios errores con raise.

EXPLICACIÓN
Cuando algo falla, Python lanza una EXCEPCIÓN y para el programa. El
mensaje (el "traceback") se lee de ABAJO ARRIBA: la última línea te dice el
tipo de error y qué ha pasado; justo encima, en qué línea.

Errores típicos:
    ValueError         int("hola")      -> el valor no sirve para esa operación
    ZeroDivisionError  10 / 0
    TypeError          "5" + 3          -> tipos que no se pueden combinar
    KeyError           d["no_existe"]   -> esa clave no está en el diccionario
    IndexError         [1, 2][5]        -> esa posición no existe
    NameError          prnt("x")        -> nombre mal escrito o sin definir

Capturar un error:
    try:
        n = int(texto)
    except ValueError:
        n = None          # si falla, en vez de romperse, hace esto

Pon dentro del try solo lo que puede fallar y captura el error concreto
(except ValueError), no cualquier error.

Lanzar un error a propósito, cuando te pasan un dato imposible:
    def raiz(x):
        if x < 0:
            raise ValueError("No hay raíz de un número negativo")
        return x ** 0.5

TU TAREA
1. a_numero(texto): convierte un número escrito en formato español a float.
   a_numero("1.234,5") -> 1234.5      a_numero("  42 ") -> 42.0
   Si el texto no es un número, devuelve None:  a_numero("n.d.") -> None
   (Pista: quita espacios, quita los puntos de miles, cambia la coma por
   punto, y prueba float() dentro de un try.)
2. dividir_seguro(a, b): devuelve a / b; si b es 0, devuelve None.
   Hazlo con try / except ZeroDivisionError, no con un if.
3. validar_porcentaje(p): si p está entre 0 y 100 (ambos incluidos)
   devuelve p / 100; si no, lanza ValueError con el mensaje que quieras.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/17_errores.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 17
- ¿Atascado?  python dojo.py pista 17
"""

# ---- TU CÓDIGO AQUÍ ----
def a_numero(texto):
    limpio = texto.strip().replace(".", "").replace(",", ".")
    try:
        return float(limpio)
    except ValueError:
        return None


def dividir_seguro(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def validar_porcentaje(p):
    if p < 0 or p > 100:
        raise ValueError(f"Porcentaje fuera de rango: {p}")
    return p / 100


# Pruebas para ti:
print(a_numero("1.234,5"))
print(a_numero("n.d."))
print(dividir_seguro(10, 0))
print(validar_porcentaje(21))
