r"""
EJERCICIO 03 · Tipos de datos y conversiones
============================================

QUÉ VAS A APRENDER
- Los tipos básicos: int, float, str y bool.
- A convertir de un tipo a otro.

EXPLICACIÓN
Cada valor tiene un TIPO. Los cuatro básicos:

    int     números enteros            42, -7
    float   números decimales          3.14, 0.21
    str     texto (string)             "hola", "42"   <- ¡esto es texto, no número!
    bool    verdadero o falso          True, False

type() te dice el tipo:   type(42) es int,   type("42") es str

Muy importante: "42" + "8" no suma, PEGA textos: da "428".
Para operar con números que vienen como texto (de un archivo, de un
formulario...) hay que convertirlos:

    int("42")      -> 42          float("3.5")  -> 3.5
    str(42)        -> "42"        round(3.14159, 2) -> 3.14

Las comparaciones devuelven bool:
    5 > 3   -> True        5 == 3  -> False   (== compara; = asigna)
    5 != 3  -> True  (distinto)    5 >= 5  -> True

TU TAREA
Abajo tienes dos datos que han llegado como texto.
1. Crea precio convirtiendo precio_texto a decimal (float).
2. Crea unidades convirtiendo unidades_texto a entero (int).
3. Calcula total = precio * unidades.
4. Crea total_redondeado con total redondeado a 2 decimales (round).
5. Crea es_caro, que debe valer True si total es mayor que 50 (usa una comparación,
   no escribas True a mano).
6. Crea frase con el texto "Total: " seguido de total_redondeado
   (pista: para pegar texto y número, convierte el número con str()).
7. Muestra frase y el tipo de total con print(type(total)).

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/03_tipos.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 3
- ¿Atascado?  python dojo.py pista 3
"""

# ---- DATOS (no los cambies) ----
precio_texto = "19.99"
unidades_texto = "3"

# ---- TU CÓDIGO AQUÍ ----
precio = float(precio_texto)
unidades = int(unidades_texto)
total = precio * unidades
total_redondeado = round(total, 2)
es_caro = total > 50
frase = "Total: " + str(total_redondeado)

print(frase)
print(type(total))
