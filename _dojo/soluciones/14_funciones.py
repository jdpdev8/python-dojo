r"""
EJERCICIO 14 · Funciones
========================

QUÉ VAS A APRENDER
- A crear tus propias funciones con def.
- Parámetros y return.
- La diferencia entre print() y return (¡muy importante!).

EXPLICACIÓN
Una función es un bloque de código con nombre que puedes reutilizar:

    def area_rectangulo(base, altura):
        resultado = base * altura
        return resultado

    a = area_rectangulo(3, 4)     # a vale 12
    print(area_rectangulo(5, 2))  # muestra 10

- def + nombre + parámetros entre paréntesis + dos puntos.
- El cuerpo va sangrado.
- return DEVUELVE un valor a quien llamó a la función y la termina.
- Definir la función no la ejecuta: solo se ejecuta cuando la LLAMAS.

print() vs return:
    print() solo muestra algo en pantalla; el valor se pierde.
    return entrega el valor para que lo guardes o sigas operando con él.
    Una función sin return devuelve None ("nada").

    def mal(x):
        print(x * 2)      # muestra, pero no devuelve
    def bien(x):
        return x * 2

    mal(5) + 1    -> error: None + 1 no se puede
    bien(5) + 1   -> 11

A partir de aquí, el corrector LLAMA a tus funciones con distintos datos y
comprueba lo que devuelven. Lo que pongas debajo de las funciones (los print
de prueba) es solo para ti.

TU TAREA
Sustituye cada  pass  por el código de la función:
1. saludar(nombre): devuelve el texto "Hola, <nombre>!"   ->  saludar("Ana") -> "Hola, Ana!"
2. calcular_margen(ventas, costes): devuelve (ventas - costes) / ventas
3. es_par(n): devuelve True si n es par y False si no (pista: n % 2).
4. precio_con_descuento(precio, porcentaje): aplica el descuento y devuelve
   el resultado redondeado a 2 decimales.
   precio_con_descuento(80, 25) -> 60.0

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/14_funciones.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 14
- ¿Atascado?  python dojo.py pista 14
"""

# ---- TU CÓDIGO AQUÍ ----
def saludar(nombre):
    return f"Hola, {nombre}!"


def calcular_margen(ventas, costes):
    return (ventas - costes) / ventas


def es_par(n):
    return n % 2 == 0


def precio_con_descuento(precio, porcentaje):
    return round(precio * (1 - porcentaje / 100), 2)


# Pruebas para ti (puedes cambiarlas):
print(saludar("Ana"))
print(calcular_margen(1200, 850))
print(es_par(7))
print(precio_con_descuento(80, 25))
