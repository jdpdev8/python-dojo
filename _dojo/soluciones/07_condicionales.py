r"""
EJERCICIO 07 · Tomar decisiones: if, elif, else
===============================================

QUÉ VAS A APRENDER
- A ejecutar código solo si se cumple una condición.
- La sangría (indentación), que en Python es obligatoria.

EXPLICACIÓN
    nota = 6.5
    if nota >= 9:
        print("Sobresaliente")
    elif nota >= 5:
        print("Aprobado")
    else:
        print("Suspenso")

- Python comprueba las condiciones de arriba abajo y ejecuta SOLO el primer
  bloque cuya condición sea verdadera. Si ninguna lo es, ejecuta el else.
- elif y else son opcionales. Puedes poner tantos elif como quieras.
- La línea del if acaba en dos puntos :
- El bloque de dentro va SANGRADO con 4 espacios (VS Code lo hace solo al
  pulsar Enter después de los dos puntos). La sangría es lo que le dice a
  Python qué líneas van dentro del if. Si te equivocas verás un
  IndentationError.

El orden importa: si en el ejemplo pusieras primero  nota >= 5, un 9,5
diría "Aprobado", porque esa condición ya se cumple.

TU TAREA
Calcula el apalancamiento de una empresa (deuda neta / EBITDA) y clasifícalo.
1. Pide la deuda neta con el mensaje "Deuda neta: " y el EBITDA con
   "EBITDA: ". Conviértelos a float.
2. Si el EBITDA es menor o igual que 0, muestra:  EBITDA no válido
   (y nada más).
3. Si no, calcula ratio = deuda neta / EBITDA y muestra el ratio con
   1 decimal y una "x", por ejemplo:  Ratio: 3.0x
   y debajo la clasificación:
     ratio menor que 2              ->  Apalancamiento bajo
     ratio entre 2 y 4 (ambos incl.) ->  Apalancamiento moderado
     ratio mayor que 4              ->  Apalancamiento alto

El corrector prueba varios casos, incluido el límite exacto de 4,0x.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/07_condicionales.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 7
- ¿Atascado?  python dojo.py pista 7
"""

# ---- TU CÓDIGO AQUÍ ----
deuda_neta = float(input("Deuda neta: "))
ebitda = float(input("EBITDA: "))

if ebitda <= 0:
    print("EBITDA no válido")
else:
    ratio = deuda_neta / ebitda
    print(f"Ratio: {ratio:.1f}x")
    if ratio < 2:
        print("Apalancamiento bajo")
    elif ratio <= 4:
        print("Apalancamiento moderado")
    else:
        print("Apalancamiento alto")
