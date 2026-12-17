r"""
EJERCICIO 13 · Listas de diccionarios: una "tabla" de datos
===========================================================

QUÉ VAS A APRENDER
- A trabajar con datos tabulares: una lista donde cada fila es un diccionario.
- A filtrar, sumar y buscar el máximo recorriendo la tabla.

EXPLICACIÓN
Es la forma más habitual de representar una tabla en Python puro (y lo que
obtendrás al leer un CSV en el ejercicio 19). Cada diccionario es una fila
y cada clave es una columna:

    personas = [
        {"nombre": "Ana", "edad": 30},
        {"nombre": "Luis", "edad": 45},
    ]
    for p in personas:
        print(p["nombre"], p["edad"])

    personas[1]["nombre"]     -> "Luis"

Para quedarte con la fila con el valor más alto de una columna, recorre la
lista y guarda la mejor fila que has visto hasta ahora:

    mayor = personas[0]
    for p in personas:
        if p["edad"] > mayor["edad"]:
            mayor = p

TU TAREA
La lista empresas tiene cinco compañías (cifras en millones de euros).
1. nombres: lista con el nombre de cada empresa, en el mismo orden.
2. total_ventas: suma de las ventas de todas.
3. industriales: lista con los nombres de las empresas del sector "Industrial".
4. mayor_ebitda: el NOMBRE de la empresa con más EBITDA.
5. margenes: diccionario nombre -> margen EBITDA (ebitda / ventas)
   redondeado a 3 decimales. Por ejemplo, margenes["Alfa"] -> 0.15
6. Muestra cada empresa con su margen en porcentaje con 1 decimal:
       Alfa: 15.0%

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/13_lista_diccionarios.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 13
- ¿Atascado?  python dojo.py pista 13
"""

# ---- DATOS (no los cambies) ----
empresas = [
    {"nombre": "Alfa",  "sector": "Industrial", "ventas": 120, "ebitda": 18},
    {"nombre": "Beta",  "sector": "Software",   "ventas": 45,  "ebitda": 13.5},
    {"nombre": "Gamma", "sector": "Industrial", "ventas": 210, "ebitda": 25.2},
    {"nombre": "Delta", "sector": "Alimentación", "ventas": 80, "ebitda": 9.6},
    {"nombre": "Épsilon", "sector": "Industrial", "ventas": 60, "ebitda": 4.8},
]

# ---- TU CÓDIGO AQUÍ ----
nombres = []
total_ventas = 0
industriales = []
mayor = empresas[0]
margenes = {}

for e in empresas:
    nombres.append(e["nombre"])
    total_ventas += e["ventas"]
    if e["sector"] == "Industrial":
        industriales.append(e["nombre"])
    if e["ebitda"] > mayor["ebitda"]:
        mayor = e
    margenes[e["nombre"]] = round(e["ebitda"] / e["ventas"], 3)

mayor_ebitda = mayor["nombre"]

for nombre, margen in margenes.items():
    print(f"{nombre}: {margen:.1%}")
