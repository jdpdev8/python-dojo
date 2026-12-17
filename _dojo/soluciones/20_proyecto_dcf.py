r"""
EJERCICIO 20 · Proyecto final: mini DCF
=======================================

QUÉ VAS A APRENDER
- A juntar todo lo anterior en un programa pequeño pero completo.
- El bloque  if __name__ == "__main__":

EXPLICACIÓN
Un programa bien organizado tiene funciones pequeñas que hacen una sola
cosa, y un bloque principal que las usa. Ese bloque se escribe así:

    if __name__ == "__main__":
        # esto solo se ejecuta cuando lanzas ESTE archivo directamente
        ...

Si otro programa importa tu archivo para reutilizar sus funciones, ese
bloque no se ejecuta. Es la forma estándar de separar "librería" y "programa".

Fórmulas (flujos al final de cada año, t = 1, 2, 3...):
    valor actual de un flujo  = flujo / (1 + wacc) ** t
    valor terminal (Gordon)   = último flujo * (1 + g) / (wacc - g)
    valor de empresa (EV)     = suma de los valores actuales
                                + valor terminal / (1 + wacc) ** n
                                (n = número de años proyectados)
    valor del equity          = EV - deuda neta

TU TAREA
1. descontar(flujos, wacc): devuelve la lista de valores actuales de cada
   flujo (sin redondear). El primero se descuenta 1 año, el segundo 2...
2. valor_terminal(ultimo_flujo, wacc, g): devuelve el valor terminal. Si
   wacc <= g, lanza ValueError (la fórmula no tiene sentido).
3. valor_empresa(flujos, wacc, g): devuelve el EV usando las dos funciones
   anteriores.
4. valor_equity(flujos, wacc, g, deuda_neta): devuelve EV - deuda neta.
5. sensibilidad(flujos, deuda_neta, waccs, gs): devuelve un diccionario cuya
   clave es la pareja (wacc, g) y cuyo valor es el valor del equity
   redondeado a 1 decimal, para todas las combinaciones de las listas waccs y gs.
   Ejemplo de clave:  resultado[(0.09, 0.02)]
   (Pista: un for dentro de otro for.)
6. En el bloque __main__ (ya preparado), muestra el EV y el equity del caso
   base con formato, por ejemplo:  EV: 123.4 m€
   (esta parte no se corrige: es para que veas tu programa funcionando).

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/20_proyecto_dcf.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 20
- ¿Atascado?  python dojo.py pista 20
"""

# ---- TU CÓDIGO AQUÍ ----
def descontar(flujos, wacc):
    return [f / (1 + wacc) ** t for t, f in enumerate(flujos, start=1)]


def valor_terminal(ultimo_flujo, wacc, g):
    if wacc <= g:
        raise ValueError("El WACC debe ser mayor que g")
    return ultimo_flujo * (1 + g) / (wacc - g)


def valor_empresa(flujos, wacc, g):
    n = len(flujos)
    vt = valor_terminal(flujos[-1], wacc, g)
    return sum(descontar(flujos, wacc)) + vt / (1 + wacc) ** n


def valor_equity(flujos, wacc, g, deuda_neta):
    return valor_empresa(flujos, wacc, g) - deuda_neta


def sensibilidad(flujos, deuda_neta, waccs, gs):
    tabla = {}
    for w in waccs:
        for g in gs:
            tabla[(w, g)] = round(valor_equity(flujos, w, g, deuda_neta), 1)
    return tabla


if __name__ == "__main__":
    flujos = [10, 11, 12.5, 13, 14]   # flujos de caja libre, m€
    wacc = 0.09
    g = 0.02
    deuda_neta = 40
    ev = valor_empresa(flujos, wacc, g)
    print(f"EV: {ev:.1f} m€")
    print(f"Equity: {valor_equity(flujos, wacc, g, deuda_neta):.1f} m€")
    for clave, valor in sensibilidad(flujos, deuda_neta, [0.08, 0.09, 0.10], [0.015, 0.02, 0.025]).items():
        print(clave, valor)
