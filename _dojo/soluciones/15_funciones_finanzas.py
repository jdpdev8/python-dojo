r"""
EJERCICIO 15 · Funciones con valores por defecto: calculadora financiera
=======================================================================

QUÉ VAS A APRENDER
- Parámetros con valor por defecto.
- Llamar a funciones por nombre de parámetro.
- Devolver None cuando un cálculo no tiene sentido.
- Usar una función dentro de otra.

EXPLICACIÓN
Un parámetro puede tener un valor por defecto, que se usa si no lo pasas:

    def potencia(base, exponente=2):
        return base ** exponente

    potencia(3)         -> 9     (usa exponente=2)
    potencia(3, 3)      -> 27
    potencia(base=2, exponente=5)  -> 32   (por nombre: más legible)

Los parámetros con valor por defecto van siempre al final.

Si un cálculo no tiene sentido, es habitual devolver None y que quien
llama lo compruebe:

    def dividir(a, b):
        if b == 0:
            return None
        return a / b

Fórmulas que necesitas:
    valor futuro  = capital * (1 + tasa) ** anios
    CAGR          = (final / inicial) ** (1 / anios) - 1
    múltiplo      = EV / EBITDA

TU TAREA
1. valor_futuro(capital, tasa, anios=1): devuelve el valor futuro redondeado
   a 2 decimales.     valor_futuro(1000, 0.05, 2) -> 1102.5
2. cagr(inicial, final, anios): devuelve la tasa de crecimiento anual
   compuesta (sin redondear).   cagr(100, 121, 2) -> 0.1 (aprox.)
3. multiplo(ev, ebitda): devuelve EV/EBITDA redondeado a 1 decimal; si el
   EBITDA es menor o igual que 0, devuelve None.
4. resumen_inversion(capital, tasa, anios): usa valor_futuro y devuelve
   un texto como:  "1000 € al 5.0% durante 2 años: 1102.5 €"
   (la tasa como porcentaje con 1 decimal).

CÓMO EJECUTARLO Y CORREGIRLO
- Guarda el archivo (Ctrl+S).
- Ejecutar: botón ▶ de VS Code (arriba a la derecha), o en la terminal:
      python ejercicios/15_funciones_finanzas.py
- Corregir: Ctrl+Shift+B con este archivo abierto, o en la terminal:
      python dojo.py comprobar 15
- ¿Atascado?  python dojo.py pista 15
"""

# ---- TU CÓDIGO AQUÍ ----
def valor_futuro(capital, tasa, anios=1):
    return round(capital * (1 + tasa) ** anios, 2)


def cagr(inicial, final, anios):
    return (final / inicial) ** (1 / anios) - 1


def multiplo(ev, ebitda):
    if ebitda <= 0:
        return None
    return round(ev / ebitda, 1)


def resumen_inversion(capital, tasa, anios):
    vf = valor_futuro(capital, tasa, anios)
    return f"{capital} € al {tasa:.1%} durante {anios} años: {vf} €"


# Pruebas para ti:
print(valor_futuro(1000, 0.05, 2))
print(cagr(100, 121, 2))
print(multiplo(150, 20))
print(resumen_inversion(1000, 0.05, 2))
