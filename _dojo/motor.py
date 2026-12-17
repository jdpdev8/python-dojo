"""
Motor del corrector. Lo lanza dojo.py en un proceso aparte (con límite de
tiempo) para que un bucle infinito o un error en tu código no lo bloqueen.

No necesitas tocar ni entender este archivo para hacer los ejercicios.
"""
import builtins
import io
import json
import os
import re
import sys
import traceback
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MARCA = "# ---- TU CÓDIGO AQUÍ ----"

CONSEJOS = {
    "NameError": "Usas un nombre que Python no conoce: revisa erratas, mayúsculas/minúsculas, "
                 "o si la variable se crea más abajo de donde la usas.",
    "SyntaxError": "Python no entiende cómo está escrita esa línea: revisa paréntesis y comillas "
                   "sin cerrar, y los dos puntos al final de if/for/def.",
    "IndentationError": "Problema de sangría: el bloque de dentro de if/for/def debe ir con 4 espacios "
                        "y todas sus líneas alineadas.",
    "TypeError": "Estás combinando tipos que no encajan (p. ej. texto + número) o llamando a una "
                 "función con un número de argumentos distinto del que espera.",
    "ValueError": "El valor no sirve para esa operación (p. ej. int('hola')).",
    "ZeroDivisionError": "Estás dividiendo entre cero.",
    "KeyError": "Esa clave no existe en el diccionario. Revisa cómo está escrita.",
    "IndexError": "Esa posición no existe en la lista (recuerda que empiezan en 0).",
    "FileNotFoundError": "No encuentra el archivo. Ejecuta siempre desde la carpeta raíz del dojo "
                         "y revisa la ruta.",
    "AttributeError": "Ese método no existe para ese tipo de dato (o el valor es None porque una "
                      "función no tiene return).",
    "UnboundLocalError": "Usas una variable dentro de una función antes de darle valor.",
    "EOFError": "Tu programa ha pedido más datos con input() de los que el corrector esperaba. "
                "Revisa cuántos input() tienes y en qué orden.",
}


class Falta(Exception):
    """Algo que el corrector esperaba encontrar y no está."""


def formatear_error(e, ruta):
    tipo = type(e).__name__
    linea, codigo = None, None
    if isinstance(e, SyntaxError) and e.filename and Path(e.filename).resolve() == ruta:
        linea, codigo = e.lineno, (e.text or "").strip()
    else:
        for fr in traceback.extract_tb(e.__traceback__):
            try:
                if Path(fr.filename).resolve() == ruta:
                    linea, codigo = fr.lineno, (fr.line or "").strip()
            except (OSError, ValueError):
                pass
    texto = f"{tipo}: {e}"
    if linea:
        texto = f"Línea {linea}:  {codigo}\n{texto}"
    consejo = CONSEJOS.get(tipo)
    if consejo:
        texto += f"\nConsejo: {consejo}"
    return texto


def cerca(a, b, tol=1e-6):
    return isinstance(a, (int, float)) and not isinstance(a, bool) and abs(a - b) <= tol


class Ejecucion:
    def __init__(self, ns, salida, error):
        self.ns = ns
        self.salida = salida
        self.error = error

    def lineas(self):
        return [l.strip() for l in self.salida.splitlines()]

    def contiene_linea(self, texto):
        """True si alguna línea de la salida acaba en ese texto (tolera el prompt de input delante)."""
        return any(l.endswith(texto) for l in self.lineas())

    def var(self, nombre):
        if self.error and nombre not in self.ns:
            raise Falta("Tu programa termina con un error antes de llegar aquí (mira el mensaje de arriba).")
        if nombre not in self.ns:
            raise Falta(f"No encuentro la variable «{nombre}». ¿La has creado con ese nombre exacto?")
        return self.ns[nombre]

    def fn(self, nombre):
        f = self.var(nombre)
        if not callable(f):
            raise Falta(f"«{nombre}» existe pero no es una función.")
        return f


class Prueba:
    def __init__(self, ruta):
        self.ruta = Path(ruta).resolve()
        self.resultados = []
        self.errores_programa = []

    # --- ejecutar el archivo del alumno ---
    def ejecutar(self, entradas=()):
        entrada = io.StringIO("".join(f"{e}\n" for e in entradas))
        salida = io.StringIO()
        viejo_in, viejo_out = sys.stdin, sys.stdout
        sys.stdin, sys.stdout = entrada, salida
        ns = {"__name__": "__main__", "__file__": str(self.ruta), "__builtins__": builtins}
        error = None
        try:
            codigo = compile(self.ruta.read_text(encoding="utf-8"), str(self.ruta), "exec")
            exec(codigo, ns)  # noqa: S102 — ejecutamos el ejercicio del alumno
        except SystemExit:
            pass
        except BaseException as e:  # noqa: BLE001
            if isinstance(e, KeyboardInterrupt):
                raise
            error = formatear_error(e, self.ruta)
        finally:
            sys.stdin, sys.stdout = viejo_in, viejo_out
        if error:
            msg = error
            if entradas:
                msg = f"Con los datos de prueba {list(entradas)}:\n{error}"
            if msg not in self.errores_programa:
                self.errores_programa.append(msg)
        return Ejecucion(ns, salida.getvalue(), error)

    # --- código fuente ---
    def codigo(self):
        texto = self.ruta.read_text(encoding="utf-8")
        if MARCA in texto:
            texto = texto.split(MARCA, 1)[1]
        return texto

    def codigo_sin_comentarios(self):
        lineas = []
        for l in self.codigo().splitlines():
            l = re.sub(r"#.*$", "", l)
            if l.strip():
                lineas.append(l)
        return "\n".join(lineas)

    # --- comprobaciones ---
    def check(self, desc, cond, detalle=None):
        ok, msg = False, None
        viejo_in, viejo_out = sys.stdin, sys.stdout
        sys.stdin, sys.stdout = io.StringIO(""), io.StringIO()
        try:
            ok = bool(cond())
            if not ok and detalle is not None:
                try:
                    msg = detalle() if callable(detalle) else str(detalle)
                except Exception:  # noqa: BLE001
                    msg = None
        except Falta as e:
            msg = str(e)
        except Exception as e:  # noqa: BLE001
            msg = "Al probar tu código salta un error:\n" + formatear_error(e, self.ruta)
        finally:
            sys.stdin, sys.stdout = viejo_in, viejo_out
        self.resultados.append({"desc": desc, "ok": ok, "msg": msg})


def main():
    num = sys.argv[1]
    archivo = sys.argv[2]
    os.chdir(RAIZ)
    sys.path.insert(0, str(RAIZ / "_dojo"))
    import pruebas  # noqa: E402

    p = Prueba(RAIZ / archivo)
    try:
        getattr(pruebas, f"prueba_{num}")(p)
    except Falta as e:
        p.resultados.append({"desc": "Preparar la corrección", "ok": False, "msg": str(e)})
    out = json.dumps({"resultados": p.resultados, "errores": p.errores_programa}, ensure_ascii=False)
    sys.__stdout__.write("\n@@DOJO@@" + out + "\n")
    sys.__stdout__.flush()


if __name__ == "__main__":
    main()
