r"""
EJERCICIO 11 · range() y el bucle while
=======================================

QUÉ VAS A APRENDER
- A repetir algo un número fijo de veces con range().
- A repetir mientras se cumpla una condición con while.

EXPLICACIÓN
range() genera una secuencia de números para usarla en un for:
    range(5)        -> 0, 1, 2, 3, 4          (empieza en 0, NO incluye el 5)
    range(1, 6)     -> 1, 2, 3, 4, 5
    range(0, 10, 2) -> 0, 2, 4, 6, 8          (de 2 en 2)

    for i in range(1, 4):
        print(i)              # 1, 2, 3

while repite el bloque MIENTRAS la condición sea verdadera. Úsalo cuando no
sabes de antemano cuántas vueltas habrá:

    saldo = 100
    meses = 0
    while saldo > 0:
        saldo -= 30
        meses += 1
    print(meses)              # 4

¡Cuidado! Si dentro del while nada cambia la condición, el bucle no termina
nunca (bucle infinito). Si te pasa, pulsa Ctrl+C en la terminal para
pararlo. El corrector corta cualquier programa que tarde más de 10 segundos.

TU TAREA
Parte A · Tabla de multiplicar
1. Con un for y range(), muestra la tabla del 7, del 1 al 10, con este formato:
       7 x 1 = 7
       ...
       7 x 10 = 70

Parte B · ¿Cuántos años tarda en duplicarse una inversión?
2. Empieza con capital = 1000 y una rentabilidad anual del 7 % (tasa = 0.07).
3. Con un while, multiplica el capital por (1 + tasa) cada año hasta que
   llegue o supere 2000. Cuenta los años en la variable anios.
4. capital_final: el capital al acabar, redondeado a 2 decimales.
5. Muestra:  Duplicado en 11 años: 2104.85   (con tus variables, no a mano)

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/11_range_while.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 11
- ¿Atascado?  python dojo.py pista 11
"""

# ---- TU CÓDIGO AQUÍ ----
# PARTE A
for multiplo in range(1,11):
    print(f"7 x {multiplo} = {7*multiplo}")

# PARTE B
capital = 1000
capital_duplicado = capital * 2
tasa = 0.07
anios = 0
while capital < capital_duplicado:
    capital = capital * (1 + tasa)
    anios = anios + 1
capital_final = round(capital, 2)
print(f"Duplicado en {anios} años: {capital_final}")