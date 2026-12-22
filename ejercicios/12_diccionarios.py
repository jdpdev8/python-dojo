r"""
EJERCICIO 12 · Diccionarios
===========================

QUÉ VAS A APRENDER
- A guardar datos en parejas clave -> valor.
- A leer, añadir, cambiar y recorrer un diccionario.
- El patrón "contar ocurrencias".

EXPLICACIÓN
Un diccionario guarda valores con nombre (clave), entre llaves:

    coche = {"marca": "Seat", "modelo": "Ibiza", "anio": 2020}
    coche["marca"]              -> "Seat"
    coche["color"] = "rojo"     # añade una clave nueva
    coche["anio"] = 2021        # cambia un valor existente
    del coche["modelo"]         # borra una clave
    "marca" in coche            -> True   (comprueba si existe la CLAVE)
    coche.get("precio", 0)      -> 0      (si no existe, devuelve el valor por defecto
                                           en vez de dar error)

Recorrerlo:
    for clave, valor in coche.items():
        print(clave, "->", valor)

    list(coche.keys())    -> ["marca", "anio", "color"]
    list(coche.values())  -> ["Seat", 2021, "rojo"]

Contar cuántas veces aparece cada cosa:
    conteo = {}
    for letra in "banana":
        conteo[letra] = conteo.get(letra, 0) + 1
    # conteo -> {"b": 1, "a": 3, "n": 2}

TU TAREA
Parte A · Ficha de contacto (variable contacto, ya creada)
1. Añade la clave "email" con el valor "ana@ejemplo.com".
2. Cambia la edad a 31.
3. Borra la clave "ciudad".
4. claves: lista con las claves de contacto.

Parte B · Contar palabras de la frase (variable frase, ya creada)
5. conteo: diccionario palabra -> número de veces que aparece.
   (Pista: frase.split() te da la lista de palabras.)
6. mas_repetida: la palabra que más veces aparece.
   (Pista: recorre conteo guardando la mejor hasta el momento.)
7. Muestra conteo.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/12_diccionarios.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 12
- ¿Atascado?  python dojo.py pista 12
"""

# ---- DATOS (no los cambies) ----
contacto = {"nombre": "Ana", "ciudad": "Madrid", "edad": 30}
frase = "el fondo compra el activo y el banco financia el activo"

# ---- TU CÓDIGO AQUÍ ----

# PARTE A
contacto["email"] = "ana@ejemplo.com"
contacto["edad"] = 31
del contacto["ciudad"]
claves = list(contacto.keys())

# PARTE B
conteo = {}
for palabra in frase.split():
    conteo[palabra] = conteo.get(palabra, 0) + 1

mas_repetida = ""
max_veces = 0
for palabra, veces in conteo.items():
    if  veces > max_veces:
        mas_repetida = palabra
        max_veces = veces

print(conteo)