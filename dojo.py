"""
Dojo de Python · ejercicios con autocorrección

Uso (desde la carpeta del dojo):
    python dojo.py lista
    python dojo.py comprobar 3
    python dojo.py pista 3
    python dojo.py solucion 3
    python dojo.py reiniciar 3
    python dojo.py progreso
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

if sys.version_info < (3, 8):
    print("Necesitas Python 3.8 o superior. Tienes", sys.version.split()[0])
    sys.exit(1)

RAIZ = Path(__file__).resolve().parent
DOJO = RAIZ / "_dojo"
EJERCICIOS_DIR = RAIZ / "ejercicios"
PROGRESO = RAIZ / ".progreso.json"
TIEMPO_MAX = 10  # segundos

sys.path.insert(0, str(DOJO))
from catalogo import EJERCICIOS  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass
if os.name == "nt":
    os.system("")  # activa los colores en las terminales de Windows

if sys.stdout.isatty() or os.environ.get("TERM_PROGRAM") == "vscode":
    VERDE, ROJO, AMAR, AZUL, NEG, GRIS, RST = "\033[32m", "\033[31m", "\033[33m", "\033[36m", "\033[1m", "\033[90m", "\033[0m"
else:
    VERDE = ROJO = AMAR = AZUL = NEG = GRIS = RST = ""


def ayuda():
    print(f"""
{NEG}Dojo de Python{RST} · ejercicios con autocorrección

  python dojo.py lista            Ejercicios y tu progreso
  python dojo.py comprobar 3      Corrige el ejercicio 3
  python dojo.py pista 3          Una pista
  python dojo.py solucion 3       La solución (¡inténtalo antes!)
  python dojo.py reiniciar 3      Deja el ejercicio 3 como al principio (guarda copia del tuyo)
  python dojo.py progreso         Resumen

Los ejercicios están en la carpeta ejercicios/. Ábrelos en VS Code, lee el
enunciado de arriba y escribe tu código debajo de "TU CÓDIGO AQUÍ".
Atajo: con el ejercicio abierto, Ctrl+Shift+B lo corrige.
""")


def buscar(arg):
    if not arg:
        print(f"{ROJO}Indica el número de ejercicio, por ejemplo: python dojo.py comprobar 3{RST}")
        sys.exit(1)
    nombre = re.split(r"[\\/]", arg)[-1]
    m = re.match(r"(\d+)", nombre)
    if not m:
        print(f"{ROJO}No entiendo «{arg}». Usa el número del ejercicio.{RST}")
        sys.exit(1)
    num = f"{int(m.group(1)):02d}"
    for ej in EJERCICIOS:
        if ej[0] == num:
            return ej
    print(f"{ROJO}No existe el ejercicio {num}.{RST}")
    sys.exit(1)


def cargar_progreso():
    try:
        return set(json.loads(PROGRESO.read_text(encoding="utf-8")))
    except Exception:  # noqa: BLE001
        return set()


def guardar_progreso(hechos):
    PROGRESO.write_text(json.dumps(sorted(hechos)), encoding="utf-8")


def lista():
    hechos = cargar_progreso()
    print(f"\n{NEG}Ejercicios{RST}  ({len(hechos)}/{len(EJERCICIOS)} superados)")
    for num, archivo, titulo, _ in EJERCICIOS:
        marca = f"{VERDE}✔{RST}" if num in hechos else "·"
        print(f"  {marca} {num}  {titulo}   {GRIS}ejercicios/{archivo}{RST}")
    print()


def sin_empezar(archivo):
    actual = EJERCICIOS_DIR / archivo
    plantilla = DOJO / "plantillas" / archivo
    try:
        return actual.read_text(encoding="utf-8") == plantilla.read_text(encoding="utf-8")
    except OSError:
        return False


def comprobar(arg):
    num, archivo, titulo, _ = buscar(arg)
    ruta = EJERCICIOS_DIR / archivo
    print(f"\n{NEG}Ejercicio {num} · {titulo}{RST}")
    if not ruta.exists():
        print(f"{ROJO}No encuentro ejercicios/{archivo}. Usa: python dojo.py reiniciar {num}{RST}")
        return 1
    if sin_empezar(archivo):
        print(f"{AMAR}Este ejercicio está sin empezar: abre ejercicios/{archivo} y escribe tu código.{RST}")

    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    try:
        proc = subprocess.run(
            [sys.executable, str(DOJO / "motor.py"), num, f"ejercicios/{archivo}"],
            cwd=str(RAIZ), env=env, capture_output=True, timeout=TIEMPO_MAX,
        )
    except subprocess.TimeoutExpired:
        print(f"{ROJO}Tu programa ha tardado más de {TIEMPO_MAX} segundos y lo he parado.{RST}")
        print("Lo más probable es un bucle while que no termina nunca (la condición no cambia),")
        print("o un input() de más que se queda esperando.")
        return 1

    salida = proc.stdout.decode("utf-8", errors="replace")
    if "@@DOJO@@" not in salida:
        print(f"{ROJO}El corrector no ha podido terminar. Detalle técnico:{RST}")
        print(proc.stderr.decode("utf-8", errors="replace")[-2000:])
        return 1
    datos = json.loads(salida.split("@@DOJO@@")[-1])

    if datos["errores"]:
        print(f"\n{ROJO}{NEG}Tu programa da un error al ejecutarse:{RST}")
        for e in datos["errores"][:2]:
            print("  " + e.replace("\n", "\n  "))
        print()

    total = len(datos["resultados"])
    bien = 0
    for res in datos["resultados"]:
        if res["ok"]:
            bien += 1
            print(f"  {VERDE}✔{RST} {res['desc']}")
        else:
            print(f"  {ROJO}✘{RST} {res['desc']}")
            if res.get("msg"):
                print(f"    {GRIS}" + res["msg"].replace("\n", "\n    ") + RST)
    print()
    if total and bien == total:
        print(f"{VERDE}{NEG}¡Superado! ({bien}/{total}){RST}")
        hechos = cargar_progreso()
        hechos.add(num)
        guardar_progreso(hechos)
        siguiente = next((e for e in EJERCICIOS if e[0] > num), None)
        if siguiente:
            print(f"Siguiente: ejercicios/{siguiente[1]}")
        else:
            print("Has terminado todos los ejercicios del dojo. ¡Enhorabuena!")
        return 0
    print(f"{ROJO}{NEG}{bien}/{total} comprobaciones correctas.{RST} "
          f"¿Atascado? python dojo.py pista {num}")
    return 1


def pista(arg):
    num, _, titulo, texto = buscar(arg)
    print(f"\n{AMAR}{NEG}Pista · ejercicio {num} · {titulo}{RST}\n{texto}\n")


def confirmar(pregunta):
    if "--si" in sys.argv:
        return True
    try:
        return input(f"{pregunta} (s/n) ").strip().lower() == "s"
    except EOFError:
        return False


def solucion(arg):
    num, archivo, titulo, _ = buscar(arg)
    if not confirmar(f"¿Seguro que quieres ver la solución del ejercicio {num}? Intentarlo antes es como se aprende."):
        return
    texto = (DOJO / "soluciones" / archivo).read_text(encoding="utf-8")
    marca = "# ---- TU CÓDIGO AQUÍ ----"
    if marca in texto:
        texto = texto.split(marca, 1)[1]
    print(f"\n{AMAR}{NEG}Solución propuesta · ejercicio {num}{RST}")
    print(texto.strip("\n"))
    print(f"\n{GRIS}Hay muchas soluciones válidas: si la tuya pasa el corrector, está bien.{RST}\n")


def reiniciar(arg):
    num, archivo, _, _ = buscar(arg)
    if not confirmar(f"Se va a restaurar ejercicios/{archivo} (tu versión se guarda en ejercicios/copias/). ¿Seguir?"):
        return
    actual = EJERCICIOS_DIR / archivo
    if actual.exists():
        copias = EJERCICIOS_DIR / "copias"
        copias.mkdir(exist_ok=True)
        shutil.copy2(actual, copias / archivo)
    shutil.copy2(DOJO / "plantillas" / archivo, actual)
    hechos = cargar_progreso()
    hechos.discard(num)
    guardar_progreso(hechos)
    print(f"{VERDE}Restaurado ejercicios/{archivo}.{RST}")


def main():
    args = [a for a in sys.argv[1:] if a != "--si"]
    cmd = args[0] if args else "ayuda"
    arg = args[1] if len(args) > 1 else None
    acciones = {
        "lista": lambda: lista(), "progreso": lambda: lista(),
        "comprobar": lambda: comprobar(arg), "check": lambda: comprobar(arg),
        "pista": lambda: pista(arg), "solucion": lambda: solucion(arg), "solución": lambda: solucion(arg),
        "reiniciar": lambda: reiniciar(arg),
    }
    codigo = acciones.get(cmd, ayuda)()
    sys.exit(codigo or 0)


if __name__ == "__main__":
    main()
