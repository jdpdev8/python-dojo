r"""
EJERCICIO 02 · Variables y operaciones
======================================

QUÉ VAS A APRENDER
- A guardar valores en variables.
- Las operaciones aritméticas básicas.

EXPLICACIÓN
Una variable es un nombre que apunta a un valor. Se crea con  =

    precio = 25
    unidades = 4
    total = precio * unidades     # total vale 100
    print(total)                  # muestra: 100
    print("Total:", total)        # print admite varias cosas separadas por comas

El = NO significa "igual" como en matemáticas, sino "guarda esto aquí".
Por eso es válido:  total = total + 10  (coge el valor de total, súmale 10
y guárdalo otra vez en total).

Operaciones:
    +  suma        -  resta        *  multiplicación
    /  división (siempre da decimal: 10 / 4 = 2.5)
    // división entera (10 // 4 = 2)       %  resto (10 % 4 = 2)
    ** potencia (2 ** 3 = 8)

Nombres de variables: en minúsculas y con guiones bajos (beneficio_neto).
No pueden empezar por número ni llevar espacios.
Ojo: en Python los decimales se escriben con PUNTO (0.21), no con coma.

TU TAREA
Una tienda ha vendido 40 unidades por un total de 1200 € y le han costado 850 €.
1. Crea la variable ventas con el valor 1200 y la variable costes con 850.
2. Crea unidades con el valor 40.
3. Calcula beneficio (ventas menos costes) usando las variables, no los números.
4. Calcula margen = beneficio / ventas.
5. Calcula precio_medio = ventas / unidades.
6. Muestra en pantalla beneficio, margen y precio_medio (con print).

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/02_variables.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 2
- ¿Atascado?  python dojo.py pista 2
"""

# ---- TU CÓDIGO AQUÍ ----
ventas = 1200
costes = 850
unidades = 40

beneficio = ventas - costes
margen = beneficio / ventas
precio_medio = ventas / unidades

print("Beneficio:", beneficio)
print("Margen:", margen)
print("Precio medio:", precio_medio)
