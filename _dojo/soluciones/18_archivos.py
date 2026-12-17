r"""
EJERCICIO 18 · Leer y escribir archivos de texto
================================================

QUÉ VAS A APRENDER
- A abrir archivos con with open(...).
- A leer línea a línea y a escribir un archivo nuevo.
- Rutas relativas: desde dónde se busca un archivo.

EXPLICACIÓN
Leer un archivo:
    with open("datos/notas_reunion.txt", encoding="utf-8") as f:
        for linea in f:
            print(linea.strip())    # strip() quita el salto de línea del final

Escribir un archivo ("w" = write; si ya existe, lo SOBRESCRIBE):
    with open("salida/prueba.txt", "w", encoding="utf-8") as f:
        f.write("Primera línea\n")      # \n = salto de línea
        f.write("Segunda línea\n")

- with cierra el archivo solo al terminar el bloque. Úsalo siempre.
- encoding="utf-8": ponlo siempre en Windows. Si no, las tildes y la ñ
  pueden salir mal.
- f.read() lee todo el archivo de golpe como un único texto, y
  f.readlines() lo devuelve como una lista de líneas.

Rutas relativas: "datos/notas_reunion.txt" se busca a partir de la carpeta
desde la que EJECUTAS el programa. En este kit, ejecuta siempre desde la
raíz del dojo (la carpeta que abriste en VS Code). Si ves FileNotFoundError,
casi siempre es por eso.

TU TAREA
El archivo datos/notas_reunion.txt tiene las notas de una reunión. Algunas
líneas empiezan por "ACCIÓN:" y otras están vacías.
1. contar_lineas(ruta): devuelve cuántas líneas NO vacías tiene el archivo
   (una línea con solo espacios cuenta como vacía).
2. buscar(ruta, palabra): devuelve una lista con las líneas (sin espacios
   ni saltos al principio y al final) que contienen palabra, SIN distinguir
   mayúsculas de minúsculas.
3. extraer_acciones(ruta_entrada, ruta_salida): escribe en ruta_salida una
   línea por cada línea que empiece por "ACCIÓN:", sin ese prefijo y sin
   espacios sobrantes, numeradas así:
       1. Enviar el teaser a los compradores
       2. ...
   y devuelve cuántas acciones ha escrito.
   (Pista: linea.startswith("ACCIÓN:") y linea[len("ACCIÓN:"):].)

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/18_archivos.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 18
- ¿Atascado?  python dojo.py pista 18
"""

# ---- TU CÓDIGO AQUÍ ----
def contar_lineas(ruta):
    n = 0
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            if linea.strip():
                n += 1
    return n


def buscar(ruta, palabra):
    encontradas = []
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            if palabra.lower() in linea.lower():
                encontradas.append(linea.strip())
    return encontradas


def extraer_acciones(ruta_entrada, ruta_salida):
    acciones = []
    with open(ruta_entrada, encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if linea.startswith("ACCIÓN:"):
                acciones.append(linea[len("ACCIÓN:"):].strip())
    with open(ruta_salida, "w", encoding="utf-8") as f:
        for i, accion in enumerate(acciones, start=1):
            f.write(f"{i}. {accion}\n")
    return len(acciones)


# Pruebas para ti:
print(contar_lineas("datos/notas_reunion.txt"))
print(buscar("datos/notas_reunion.txt", "comprador"))
print(extraer_acciones("datos/notas_reunion.txt", "salida/acciones.txt"))
