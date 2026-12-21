r"""
EJERCICIO 08 · Lógica: and, or, not
===================================

QUÉ VAS A APRENDER
- A combinar condiciones con and, or y not.
- A normalizar texto antes de compararlo.

EXPLICACIÓN
    a and b   -> True solo si las DOS son verdaderas
    a or b    -> True si AL MENOS UNA es verdadera
    not a     -> invierte: not True es False

    edad = 20
    tiene_carnet = True
    if edad >= 18 and tiene_carnet:
        print("Puede conducir")

Como en matemáticas, usa paréntesis para dejar claro el orden:
    a and (b or c)   no es lo mismo que   (a and b) or c

Un truco habitual: cuando preguntas "s/n", el usuario puede escribir "S",
"s" o " s ". Normaliza antes de comparar:

    respuesta = input("¿Seguir? (s/n) ").strip().lower()
    quiere_seguir = respuesta == "s"      # quiere_seguir es True o False

TU TAREA
Control de acceso a un concierto.
1. Pide la edad con "Edad: " (int).
2. Pide "¿Tienes entrada? (s/n) " y guarda en tiene_entrada True o False.
3. Pide "¿Vienes con un adulto? (s/n) " y guarda en con_adulto True o False.
   (Normaliza ambas respuestas con strip() y lower().)
4. Se puede entrar si tiene entrada Y además (es mayor de edad, 18 o más,
   O viene con un adulto).
5. Muestra  Puedes entrar  o  No puedes entrar.

El corrector introduce los datos en este orden: edad, entrada, adulto.

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/08_logica.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 8
- ¿Atascado?  python dojo.py pista 8
"""

# ---- TU CÓDIGO AQUÍ ----
edad = int(input("Edad: "))
respuesta_entrada = input("¿Tienes entrada? (s/n) ").strip().lower()
tiene_entrada = respuesta_entrada == "s" # registra respuesta a "¿Tienes entrada?" como TRUE o FALSE
respuesta_adulto = input("¿Vienes con un adulto? (s/n) ").strip().lower()
con_adulto = respuesta_adulto == "s" # registra respuesta a "¿Vienes con un adulto?" como TRUE o FALSE
if edad >= 18 and tiene_entrada:
    print("Puedes entrar")
else:
    if edad < 18 and con_adulto and tiene_entrada:
        print("Puedes entrar")
    else:
        print("No puedes entrar")