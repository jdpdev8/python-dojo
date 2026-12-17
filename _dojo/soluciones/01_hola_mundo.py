r"""
EJERCICIO 01 · Hola, Python: print() y comentarios
==================================================

QUÉ VAS A APRENDER
- A ejecutar un programa de Python.
- A mostrar cosas en pantalla con print().
- A escribir comentarios.

EXPLICACIÓN
Un programa de Python es un archivo de texto (.py) con instrucciones que el
ordenador ejecuta de arriba abajo, una línea tras otra.

print() muestra en pantalla lo que pongas entre los paréntesis:

    print("Hola")          # muestra: Hola
    print(2 + 3)           # muestra: 5      (Python hace la cuenta primero)
    print("2 + 3")         # muestra: 2 + 3  (entre comillas es texto literal)

- El texto va entre comillas, simples o dobles, da igual. Se llama "string".
- Los números van sin comillas.
- Lo que va detrás de una almohadilla # es un COMENTARIO: Python lo ignora.
  Sirve para explicar el código a otras personas (o a ti dentro de un mes).
- Este bloque entre comillas triples también lo ignora Python; aquí lo
  usamos para el enunciado.

Python respeta el orden de las operaciones de las matemáticas:
multiplicaciones y divisiones antes que sumas y restas. Los paréntesis
cambian el orden:  (2 + 3) * 4  es 20.

TU TAREA (escribe tu código debajo de la línea "TU CÓDIGO AQUÍ")
1. Muestra exactamente:  ¡Hola, Python!
2. Muestra una línea que empiece por "Me llamo " seguida de tu nombre.
3. Muestra el resultado de  2 + 3 * 4  dejando que Python haga la cuenta
   (no escribas el resultado a mano). ¿Da 20 o 14?
4. Escribe al menos un comentario explicando algo de tu código.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/01_hola_mundo.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 1
- ¿Atascado?  python dojo.py pista 1
"""

# ---- TU CÓDIGO AQUÍ ----
# Saludo inicial
print("¡Hola, Python!")
print("Me llamo Julián")
print(2 + 3 * 4)  # la multiplicación va antes que la suma: 14
