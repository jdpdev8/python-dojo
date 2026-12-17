r"""
EJERCICIO 04 · Trabajar con textos (strings)
============================================

QUÉ VAS A APRENDER
- Métodos de los strings: strip, upper, lower, title, replace, split.
- len() y el operador in.
- A acceder a letras por posición.

EXPLICACIÓN
Los strings traen "métodos": funciones que se llaman con un punto detrás.

    texto = "  hola mundo  "
    texto.strip()             -> "hola mundo"     (quita espacios de los extremos)
    texto.upper()             -> "  HOLA MUNDO  "
    "HOLA".lower()            -> "hola"
    "hola mundo".title()      -> "Hola Mundo"     (mayúscula inicial en cada palabra)
    "hola mundo".replace("o", "0")  -> "h0la mund0"
    "hola mundo".split()      -> ["hola", "mundo"]   (lo trocea por espacios; es una lista)

Los métodos NO cambian la variable original: devuelven un texto nuevo. Si
quieres conservarlo, guárdalo:  limpio = texto.strip()
Y se pueden encadenar:  texto.strip().upper()

    len("hola")               -> 4   (número de caracteres)
    "mun" in "hola mundo"     -> True
    "hola"[0]                 -> "h"   (las posiciones empiezan en 0)
    "hola"[-1]                -> "a"   (los negativos cuentan desde el final)

TU TAREA
El nombre del cliente ha llegado mal escrito desde un formulario.
1. limpio: el nombre sin los espacios de los extremos.
2. nombre_bonito: limpio con mayúscula inicial en cada palabra -> "Ana López García"
3. mayusculas: limpio todo en mayúsculas.
4. longitud: número de caracteres de limpio.
5. primer_nombre: la primera palabra de nombre_bonito (usa split() y la posición 0).
6. inicial: la primera letra de nombre_bonito.
7. tiene_lopez: True si "lópez" aparece en limpio (usa in).
8. Muestra nombre_bonito con print.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/04_textos.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 4
- ¿Atascado?  python dojo.py pista 4
"""

# ---- DATOS (no los cambies) ----
cliente = "   ana lópez garcía   "

# ---- TU CÓDIGO AQUÍ ----
limpio = cliente.strip()
nombre_bonito = limpio.title()
mayusculas = limpio.upper()
longitud = len(limpio)
primer_nombre = nombre_bonito.split()[0]
inicial = nombre_bonito[0]
tiene_lopez = "lópez" in limpio

print(nombre_bonito)
