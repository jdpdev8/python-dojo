r"""
EJERCICIO 06 · Pedir datos al usuario con input()
=================================================

QUÉ VAS A APRENDER
- A pedir datos por teclado con input().
- Por qué hay que convertir lo que devuelve input().

EXPLICACIÓN
input() muestra un mensaje, espera a que escribas algo y pulses Enter, y
devuelve lo que has escrito:

    ciudad = input("¿De dónde eres? ")
    print("Vives en", ciudad)

input() SIEMPRE devuelve un str, aunque escribas un número. Si necesitas
operar con él, conviértelo:

    unidades = int(input("¿Cuántas unidades? "))
    print(unidades * 2)

Si no lo conviertes, "5" * 2 da "55" (repite el texto). Pruébalo.

Al ejecutar este archivo con ▶, el programa se parará esperando que
escribas en la terminal. El corrector, en cambio, escribe por ti unos
datos de prueba.

TU TAREA
1. Pide el nombre con el mensaje:  ¿Cómo te llamas?
2. Pide la edad con el mensaje:    ¿Cuántos años tienes?   y conviértela a int.
3. Muestra exactamente (con los datos que escriba el usuario):
       Hola Ana, el año que viene tendrás 31 años.
   (Este ejemplo es para Ana y 30 años; tu programa debe funcionar con
   cualquier nombre y edad.)
4. Pide el precio de un producto con el mensaje:  Precio:
   y muestra el precio con IVA (21 %) con 2 decimales, así:
       Con IVA: 121.00
   (ese ejemplo es para un precio de 100)

Ojo: el corrector introduce los datos en este orden: nombre, edad, precio.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/06_input.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 6
- ¿Atascado?  python dojo.py pista 6
"""

# ---- TU CÓDIGO AQUÍ ----
nombre = input("¿Cómo te llamas? ")
edad = int(input("¿Cuántos años tienes? "))
print(f"Hola {nombre}, el año que viene tendrás {edad + 1} años.")

precio = float(input("Precio: "))
print(f"Con IVA: {precio * 1.21:.2f}")
