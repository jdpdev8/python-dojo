r"""
EJERCICIO 05 · f-strings y formato de números
=============================================

QUÉ VAS A APRENDER
- A construir textos con variables dentro (f-strings).
- A dar formato a números: decimales, miles y porcentajes.

EXPLICACIÓN
Un f-string es un texto con una f delante. Lo que pongas entre llaves {} se
sustituye por su valor:

    nombre = "Ana"
    edad = 30
    f"{nombre} tiene {edad} años"        -> "Ana tiene 30 años"
    f"El doble es {edad * 2}"            -> "El doble es 60"

Después de dos puntos dentro de las llaves puedes indicar el FORMATO:

    x = 1234567.891
    f"{x:.2f}"       -> "1234567.89"        (2 decimales)
    f"{x:,.2f}"      -> "1,234,567.89"      (separador de miles + 2 decimales)
    f"{0.2345:.1%}"  -> "23.5%"             (porcentaje con 1 decimal)

Python usa el formato anglosajón (coma para miles, punto para decimales).
Para pasarlo al formato español hay un truco con replace en tres pasos:

    "1,234,567.89".replace(",", "X")   -> "1X234X567.89"
                  .replace(".", ",")   -> "1X234X567,89"
                  .replace("X", ".")   -> "1.234.567,89"

TU TAREA
1. texto_valor: valor con separador de miles y 2 decimales -> "1,234,567.89"
2. texto_es: texto_valor en formato español -> "1.234.567,89"
3. texto_margen: margen como porcentaje con 1 decimal -> "23.5%"
4. linea: exactamente este texto, construido con un f-string a partir de
   empresa, texto_es y texto_margen:
       Acme Industrial vale 1.234.567,89 € con un margen del 23.5%
5. Muestra linea.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/05_fstrings.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 5
- ¿Atascado?  python dojo.py pista 5
"""

# ---- DATOS (no los cambies) ----
empresa = "Acme Industrial"
valor = 1234567.891
margen = 0.23456

# ---- TU CÓDIGO AQUÍ ----
texto_valor = f"{valor:,.2f}"
texto_es = texto_valor.replace(",", "X").replace(".", ",").replace("X", ".")
texto_margen = f"{margen:.1%}"
linea = f"{empresa} vale {texto_es} € con un margen del {texto_margen}"
print(linea)
