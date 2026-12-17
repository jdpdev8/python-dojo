"""
Pruebas de cada ejercicio. ¡Spoiler! Aquí se ve lo que se espera de cada uno.
"""
import csv
import inspect
import os
import re

from motor import cerca

NOTAS = "datos/notas_reunion.txt"


def _sin_espacios(texto):
    return re.sub(r"\s+", "", texto)


# ---------------------------------------------------------------- 01
def prueba_01(p):
    r = p.ejecutar()
    L = r.lineas()
    p.check("Muestra «¡Hola, Python!»", lambda: "¡Hola, Python!" in L,
            "No encuentro una línea exactamente igual. Revisa signos, mayúsculas y la coma.")
    p.check("Muestra una línea «Me llamo ...» con tu nombre",
            lambda: any(l.startswith("Me llamo ") and len(l) > 9 for l in L))
    p.check("Muestra el resultado de 2 + 3 * 4", lambda: "14" in L)
    p.check("La operación la calcula Python (aparece 2 + 3 * 4 en el código)",
            lambda: "2+3*4" in _sin_espacios(p.codigo_sin_comentarios()))
    p.check("Hay al menos un comentario en tu código", lambda: "#" in p.codigo())


# ---------------------------------------------------------------- 02
def prueba_02(p):
    r = p.ejecutar()
    p.check("ventas = 1200, costes = 850, unidades = 40",
            lambda: r.var("ventas") == 1200 and r.var("costes") == 850 and r.var("unidades") == 40)
    p.check("beneficio = 350", lambda: r.var("beneficio") == 350, lambda: f"beneficio vale {r.var('beneficio')!r}")
    p.check("beneficio se calcula con las variables (ventas - costes)",
            lambda: "beneficio=ventas-costes" in _sin_espacios(p.codigo_sin_comentarios()))
    p.check("margen ≈ 0.2917", lambda: cerca(r.var("margen"), 350 / 1200), lambda: f"margen vale {r.var('margen')!r}")
    p.check("precio_medio = 30", lambda: cerca(r.var("precio_medio"), 30))
    p.check("Muestra los resultados con print", lambda: "350" in r.salida and "30" in r.salida and "0.29" in r.salida)


# ---------------------------------------------------------------- 03
def prueba_03(p):
    r = p.ejecutar()
    p.check("precio es un float con valor 19.99",
            lambda: type(r.var("precio")) is float and r.var("precio") == 19.99,
            lambda: f"precio vale {r.var('precio')!r} (tipo {type(r.var('precio')).__name__})")
    p.check("unidades es un int con valor 3",
            lambda: type(r.var("unidades")) is int and r.var("unidades") == 3,
            lambda: f"unidades vale {r.var('unidades')!r} (tipo {type(r.var('unidades')).__name__})")
    p.check("total ≈ 59.97", lambda: cerca(r.var("total"), 59.97, 1e-9))
    p.check("total_redondeado = 59.97", lambda: r.var("total_redondeado") == 59.97)
    p.check("es_caro es True y se calcula con una comparación",
            lambda: r.var("es_caro") is True and re.search(r"es_caro\s*=.*[<>]", p.codigo_sin_comentarios()))
    p.check("frase = «Total: 59.97»", lambda: r.var("frase") == "Total: 59.97",
            lambda: f"frase vale {r.var('frase')!r}")
    p.check("Muestra la frase y el tipo de total",
            lambda: "Total: 59.97" in r.salida and "<class 'float'>" in r.salida)


# ---------------------------------------------------------------- 04
def prueba_04(p):
    r = p.ejecutar()
    limpio = "ana lópez garcía"
    p.check("limpio sin espacios en los extremos", lambda: r.var("limpio") == limpio,
            lambda: f"limpio vale {r.var('limpio')!r}")
    p.check("nombre_bonito = «Ana López García»", lambda: r.var("nombre_bonito") == "Ana López García")
    p.check("mayusculas = «ANA LÓPEZ GARCÍA»", lambda: r.var("mayusculas") == "ANA LÓPEZ GARCÍA")
    p.check(f"longitud = {len(limpio)}", lambda: r.var("longitud") == len(limpio),
            lambda: f"longitud vale {r.var('longitud')!r}. ¿Has medido limpio y no cliente?")
    p.check("primer_nombre = «Ana»", lambda: r.var("primer_nombre") == "Ana")
    p.check("inicial = «A»", lambda: r.var("inicial") == "A")
    p.check("tiene_lopez es True (usando in)",
            lambda: r.var("tiene_lopez") is True and " in " in p.codigo_sin_comentarios())
    p.check("Muestra nombre_bonito", lambda: "Ana López García" in r.lineas())


# ---------------------------------------------------------------- 05
def prueba_05(p):
    r = p.ejecutar()
    linea = "Acme Industrial vale 1.234.567,89 € con un margen del 23.5%"
    p.check("texto_valor = «1,234,567.89»", lambda: r.var("texto_valor") == "1,234,567.89",
            lambda: f"texto_valor vale {r.var('texto_valor')!r}")
    p.check("texto_es = «1.234.567,89»", lambda: r.var("texto_es") == "1.234.567,89",
            lambda: f"texto_es vale {r.var('texto_es')!r}")
    p.check("texto_margen = «23.5%»", lambda: r.var("texto_margen") == "23.5%",
            lambda: f"texto_margen vale {r.var('texto_margen')!r}")
    p.check("linea tiene exactamente el texto pedido", lambda: r.var("linea") == linea,
            lambda: f"linea vale:\n      {r.var('linea')!r}\n    y debería ser:\n      {linea!r}")
    p.check("Usas f-strings", lambda: re.search(r"""\bf["']""", p.codigo_sin_comentarios()))
    p.check("Muestra linea", lambda: linea in r.lineas())


# ---------------------------------------------------------------- 06
def prueba_06(p):
    r1 = p.ejecutar(["Ana", "30", "100"])
    p.check("Con Ana y 30: «Hola Ana, el año que viene tendrás 31 años.»",
            lambda: r1.contiene_linea("Hola Ana, el año que viene tendrás 31 años."),
            lambda: f"Tu programa ha mostrado:\n{r1.salida}")
    p.check("Con precio 100: «Con IVA: 121.00»", lambda: r1.contiene_linea("Con IVA: 121.00"))
    r2 = p.ejecutar(["Luis", "45", "19.99"])
    p.check("Con Luis y 45: «Hola Luis, el año que viene tendrás 46 años.»",
            lambda: r2.contiene_linea("Hola Luis, el año que viene tendrás 46 años."),
            "¿Estás usando los datos del input o escribiste Ana/31 a mano?")
    p.check("Con precio 19.99: «Con IVA: 24.19»", lambda: r2.contiene_linea("Con IVA: 24.19"))
    p.check("Usa input() tres veces", lambda: p.codigo_sin_comentarios().count("input(") == 3)


# ---------------------------------------------------------------- 07
def prueba_07(p):
    clases = ["Apalancamiento bajo", "Apalancamiento moderado", "Apalancamiento alto"]
    casos = [("10", "10", "1.0x", 0), ("30", "10", "3.0x", 1), ("40", "10", "4.0x", 1), ("50", "10", "5.0x", 2)]
    for deuda, ebitda, ratio, i in casos:
        r = p.ejecutar([deuda, ebitda])
        p.check(f"Deuda {deuda} / EBITDA {ebitda}: «Ratio: {ratio}» y «{clases[i]}»",
                lambda r=r, ratio=ratio, i=i: r.contiene_linea(f"Ratio: {ratio}")
                and r.contiene_linea(clases[i])
                and sum(r.contiene_linea(c) for c in clases) == 1,
                lambda r=r: f"Tu programa ha mostrado:\n{r.salida}")
    r = p.ejecutar(["10", "0"])
    p.check("EBITDA 0: «EBITDA no válido» y nada de ratio",
            lambda: r.contiene_linea("EBITDA no válido") and "Ratio" not in r.salida,
            lambda: f"Tu programa ha mostrado:\n{r.salida}")


# ---------------------------------------------------------------- 08
def prueba_08(p):
    casos = [
        (("20", "s", "n"), True, "20 años, con entrada"),
        (("15", "s", "s"), True, "15 años, con entrada y con adulto"),
        (("15", "s", "n"), False, "15 años, con entrada, sin adulto"),
        (("30", "n", "s"), False, "30 años, sin entrada"),
        (("16", " S ", "S"), True, "16 años, respuestas « S » y «S» (normalizar)"),
    ]
    for entradas, puede, desc in casos:
        r = p.ejecutar(list(entradas))
        esperado = "Puedes entrar" if puede else "No puedes entrar"
        p.check(f"{desc} -> «{esperado}»",
                lambda r=r, puede=puede: (r.contiene_linea("Puedes entrar") and not r.contiene_linea("No puedes entrar"))
                if puede else r.contiene_linea("No puedes entrar"),
                lambda r=r: f"Tu programa ha mostrado:\n{r.salida}")


# ---------------------------------------------------------------- 09
def prueba_09(p):
    r = p.ejecutar()
    p.check("compra = ['agua', 'pan', 'huevos', 'café']",
            lambda: r.var("compra") == ["agua", "pan", "huevos", "café"],
            lambda: f"compra vale {r.var('compra')!r}")
    p.check("primero = 'agua' y ultimo = 'café'", lambda: r.var("primero") == "agua" and r.var("ultimo") == "café")
    p.check("n_productos = 4", lambda: r.var("n_productos") == 4)
    p.check("total = 97.75", lambda: cerca(r.var("total"), 97.75))
    p.check("maximo = 45 y minimo = 3", lambda: r.var("maximo") == 45 and r.var("minimo") == 3)
    p.check("ordenados de menor a mayor", lambda: r.var("ordenados") == [3, 7.25, 12.5, 30, 45])
    p.check("tres_mayores = [45, 30, 12.5]", lambda: r.var("tres_mayores") == [45, 30, 12.5],
            lambda: f"tres_mayores vale {r.var('tres_mayores')!r}")


# ---------------------------------------------------------------- 10
def prueba_10(p):
    r = p.ejecutar()
    p.check("total = 760", lambda: r.var("total") == 760)
    p.check("total calculado con un bucle (sin sum())",
            lambda: "sum(" not in p.codigo_sin_comentarios() and "for " in p.codigo_sin_comentarios())
    p.check("acumulado = [100, 220, 310, 460, 590, 760]",
            lambda: r.var("acumulado") == [100, 220, 310, 460, 590, 760],
            lambda: f"acumulado vale {r.var('acumulado')!r}")
    p.check("meses_fuertes = 3", lambda: r.var("meses_fuertes") == 3,
            lambda: f"meses_fuertes vale {r.var('meses_fuertes')!r}. ¿«mayor que» o «mayor o igual»?")
    meses = [100, 120, 90, 150, 130, 170]
    p.check("Muestra «Mes 1: 100» ... «Mes 6: 170»",
            lambda: all(f"Mes {i}: {v}" in r.lineas() for i, v in enumerate(meses, start=1)))


# ---------------------------------------------------------------- 11
def prueba_11(p):
    r = p.ejecutar()
    p.check("Muestra la tabla del 7 completa (7 x 1 = 7 ... 7 x 10 = 70)",
            lambda: all(f"7 x {i} = {7 * i}" in r.lineas() for i in range(1, 11)),
            lambda: "Revisa el formato exacto y que llegue hasta el 10 (range no incluye el final).")
    p.check("Usa for con range()", lambda: "range(" in p.codigo_sin_comentarios())
    p.check("Usa un bucle while", lambda: "while " in p.codigo_sin_comentarios())
    p.check("anios = 11", lambda: r.var("anios") == 11, lambda: f"anios vale {r.var('anios')!r}")
    p.check("capital_final = 2104.85", lambda: r.var("capital_final") == 2104.85,
            lambda: f"capital_final vale {r.var('capital_final')!r}")
    p.check("Muestra «Duplicado en 11 años: 2104.85»", lambda: r.contiene_linea("Duplicado en 11 años: 2104.85"))


# ---------------------------------------------------------------- 12
def prueba_12(p):
    r = p.ejecutar()
    frase = "el fondo compra el activo y el banco financia el activo"
    esperado = {}
    for w in frase.split():
        esperado[w] = esperado.get(w, 0) + 1
    p.check("contacto tiene email, edad 31 y no tiene ciudad",
            lambda: r.var("contacto") == {"nombre": "Ana", "edad": 31, "email": "ana@ejemplo.com"},
            lambda: f"contacto vale {r.var('contacto')!r}")
    p.check("claves es una lista con las claves de contacto",
            lambda: isinstance(r.var("claves"), list) and sorted(r.var("claves")) == ["edad", "email", "nombre"])
    p.check("conteo correcto", lambda: r.var("conteo") == esperado, lambda: f"conteo vale {r.var('conteo')!r}")
    p.check("mas_repetida = 'el'", lambda: r.var("mas_repetida") == "el",
            lambda: f"mas_repetida vale {r.var('mas_repetida')!r}")


# ---------------------------------------------------------------- 13
def prueba_13(p):
    r = p.ejecutar()
    p.check("nombres en orden", lambda: r.var("nombres") == ["Alfa", "Beta", "Gamma", "Delta", "Épsilon"])
    p.check("total_ventas = 515", lambda: cerca(r.var("total_ventas"), 515))
    p.check("industriales = ['Alfa', 'Gamma', 'Épsilon']",
            lambda: r.var("industriales") == ["Alfa", "Gamma", "Épsilon"],
            lambda: f"industriales vale {r.var('industriales')!r}")
    p.check("mayor_ebitda = 'Gamma' (el nombre, no el diccionario)", lambda: r.var("mayor_ebitda") == "Gamma",
            lambda: f"mayor_ebitda vale {r.var('mayor_ebitda')!r}")
    esperado = {"Alfa": 0.15, "Beta": 0.3, "Gamma": 0.12, "Delta": 0.12, "Épsilon": 0.08}
    p.check("margenes correcto (3 decimales)", lambda: r.var("margenes") == esperado,
            lambda: f"margenes vale {r.var('margenes')!r}")
    p.check("Muestra «Alfa: 15.0%» ... «Épsilon: 8.0%»",
            lambda: "Alfa: 15.0%" in r.lineas() and "Épsilon: 8.0%" in r.lineas())


# ---------------------------------------------------------------- 14
def prueba_14(p):
    r = p.ejecutar()
    p.check("saludar('Ana') -> 'Hola, Ana!'", lambda: r.fn("saludar")("Ana") == "Hola, Ana!",
            lambda: f"devuelve {r.fn('saludar')('Ana')!r}. ¿Usas return y no print?")
    p.check("saludar('Luis') -> 'Hola, Luis!'", lambda: r.fn("saludar")("Luis") == "Hola, Luis!")
    p.check("calcular_margen(1200, 850) ≈ 0.2917", lambda: cerca(r.fn("calcular_margen")(1200, 850), 350 / 1200),
            lambda: f"devuelve {r.fn('calcular_margen')(1200, 850)!r}")
    p.check("calcular_margen(100, 100) -> 0", lambda: cerca(r.fn("calcular_margen")(100, 100), 0))
    p.check("es_par(4) -> True, es_par(7) -> False, es_par(0) -> True",
            lambda: r.fn("es_par")(4) is True and r.fn("es_par")(7) is False and r.fn("es_par")(0) is True,
            "Debe devolver exactamente True o False.")
    p.check("precio_con_descuento(80, 25) -> 60.0", lambda: r.fn("precio_con_descuento")(80, 25) == 60.0,
            lambda: f"devuelve {r.fn('precio_con_descuento')(80, 25)!r}")
    p.check("precio_con_descuento(19.99, 10) -> 17.99", lambda: r.fn("precio_con_descuento")(19.99, 10) == 17.99,
            lambda: f"devuelve {r.fn('precio_con_descuento')(19.99, 10)!r}. ¿Has redondeado a 2 decimales?")


# ---------------------------------------------------------------- 15
def prueba_15(p):
    r = p.ejecutar()
    vf = lambda *a, **k: r.fn("valor_futuro")(*a, **k)  # noqa: E731
    p.check("valor_futuro(1000, 0.05, 2) -> 1102.5", lambda: vf(1000, 0.05, 2) == 1102.5,
            lambda: f"devuelve {vf(1000, 0.05, 2)!r}")
    p.check("valor_futuro(1000, 0.05) usa anios=1 por defecto -> 1050.0", lambda: vf(1000, 0.05) == 1050.0)
    p.check("valor_futuro(500, 0.1, 3) -> 665.5", lambda: vf(500, 0.1, 3) == 665.5)
    p.check("cagr(100, 121, 2) ≈ 0.10", lambda: cerca(r.fn("cagr")(100, 121, 2), 0.1, 1e-9))
    p.check("cagr(50, 100, 5) ≈ 0.1487", lambda: cerca(r.fn("cagr")(50, 100, 5), 2 ** 0.2 - 1, 1e-9))
    p.check("multiplo(150, 20) -> 7.5", lambda: r.fn("multiplo")(150, 20) == 7.5)
    p.check("multiplo(100, 0) y multiplo(100, -5) -> None",
            lambda: r.fn("multiplo")(100, 0) is None and r.fn("multiplo")(100, -5) is None)
    esperado = "1000 € al 5.0% durante 2 años: 1102.5 €"
    p.check("resumen_inversion(1000, 0.05, 2) con el texto pedido",
            lambda: r.fn("resumen_inversion")(1000, 0.05, 2) == esperado,
            lambda: f"devuelve:\n      {r.fn('resumen_inversion')(1000, 0.05, 2)!r}\n    debería ser:\n      {esperado!r}")
    esperado2 = f"2500 € al 7.0% durante 10 años: {round(2500 * 1.07 ** 10, 2)} €"
    p.check("resumen_inversion(2500, 0.07, 10) también funciona",
            lambda: r.fn("resumen_inversion")(2500, 0.07, 10) == esperado2)


# ---------------------------------------------------------------- 16
def prueba_16(p):
    r = p.ejecutar()
    p.check("media([4, 8, 6]) -> 6 y media([1, 2]) -> 1.5",
            lambda: cerca(r.fn("media")([4, 8, 6]), 6) and cerca(r.fn("media")([1, 2]), 1.5))
    p.check("media([]) -> None", lambda: r.fn("media")([]) is None)
    p.check("filtrar_mayores([5, 12, 8, 20], 8) -> [12, 20]",
            lambda: r.fn("filtrar_mayores")([5, 12, 8, 20], 8) == [12, 20],
            lambda: f"devuelve {r.fn('filtrar_mayores')([5, 12, 8, 20], 8)!r}")
    p.check("filtrar_mayores usa una list comprehension",
            lambda: re.search(r"\[[^\]]*\bfor\b", inspect.getsource(r.fn("filtrar_mayores"))))
    p.check("aplicar_iva([100, 10]) -> [121.0, 12.1]", lambda: r.fn("aplicar_iva")([100, 10]) == [121.0, 12.1])
    p.check("aplicar_iva([100], iva=0.1) -> [110.0]", lambda: r.fn("aplicar_iva")([100], iva=0.1) == [110.0])
    p.check("cuadrados_pares(6) -> [4, 16, 36] y cuadrados_pares(1) -> []",
            lambda: r.fn("cuadrados_pares")(6) == [4, 16, 36] and r.fn("cuadrados_pares")(1) == [],
            lambda: f"cuadrados_pares(6) devuelve {r.fn('cuadrados_pares')(6)!r}")
    p.check("crecimientos([100, 110, 99]) -> [0.1, -0.1]",
            lambda: r.fn("crecimientos")([100, 110, 99]) == [0.1, -0.1],
            lambda: f"devuelve {r.fn('crecimientos')([100, 110, 99])!r}")
    p.check("crecimientos([50]) -> []", lambda: r.fn("crecimientos")([50]) == [])


# ---------------------------------------------------------------- 17
def prueba_17(p):
    r = p.ejecutar()
    an = lambda t: r.fn("a_numero")(t)  # noqa: E731
    p.check("a_numero('1.234,5') -> 1234.5", lambda: an("1.234,5") == 1234.5, lambda: f"devuelve {an('1.234,5')!r}")
    p.check("a_numero('  42 ') -> 42.0", lambda: an("  42 ") == 42.0)
    p.check("a_numero('-3,25') -> -3.25", lambda: an("-3,25") == -3.25)
    p.check("a_numero('n.d.') y a_numero('') -> None", lambda: an("n.d.") is None and an("") is None)
    p.check("dividir_seguro(10, 4) -> 2.5 y dividir_seguro(10, 0) -> None",
            lambda: r.fn("dividir_seguro")(10, 4) == 2.5 and r.fn("dividir_seguro")(10, 0) is None)
    p.check("dividir_seguro usa try / except ZeroDivisionError",
            lambda: "try" in inspect.getsource(r.fn("dividir_seguro"))
            and "ZeroDivisionError" in inspect.getsource(r.fn("dividir_seguro")))
    p.check("validar_porcentaje(21) -> 0.21, (0) -> 0, (100) -> 1",
            lambda: cerca(r.fn("validar_porcentaje")(21), 0.21) and cerca(r.fn("validar_porcentaje")(0), 0)
            and cerca(r.fn("validar_porcentaje")(100), 1))

    def lanza(valor):
        try:
            r.fn("validar_porcentaje")(valor)
        except ValueError:
            return True
        return False
    p.check("validar_porcentaje(150) y (-1) lanzan ValueError", lambda: lanza(150) and lanza(-1),
            "Usa raise ValueError(...) cuando el valor esté fuera de rango.")


# ---------------------------------------------------------------- 18
def prueba_18(p):
    os.makedirs("salida", exist_ok=True)
    r = p.ejecutar()
    p.check("contar_lineas(notas) -> 9", lambda: r.fn("contar_lineas")(NOTAS) == 9,
            lambda: f"devuelve {r.fn('contar_lineas')(NOTAS)!r}. ¿Cuentas como vacía una línea con solo espacios?")
    esperado = [
        "ACCIÓN: Enviar el teaser a los compradores",
        "El cliente pide revisar la lista de compradores financieros.",
        "Se comenta que dos compradores estratégicos han pedido más información.",
    ]
    p.check("buscar(notas, 'COMPRADOR') encuentra las 3 líneas (sin distinguir mayúsculas)",
            lambda: r.fn("buscar")(NOTAS, "COMPRADOR") == esperado,
            lambda: f"devuelve {r.fn('buscar')(NOTAS, 'COMPRADOR')!r}")
    p.check("buscar(notas, 'xyz') -> []", lambda: r.fn("buscar")(NOTAS, "xyz") == [])
    destino = "salida/_prueba_acciones.txt"
    n = {}
    p.check("extraer_acciones devuelve 3", lambda: n.setdefault("v", r.fn("extraer_acciones")(NOTAS, destino)) == 3)
    contenido = ("1. Enviar el teaser a los compradores\n"
                 "2. Actualizar el modelo con el cierre de noviembre\n"
                 "3. Preparar el borrador del cuaderno de venta")

    def leido():
        with open(destino, encoding="utf-8") as f:
            return f.read().strip()
    p.check("El archivo de salida tiene las 3 acciones numeradas", lambda: leido() == contenido,
            lambda: f"El archivo contiene:\n{leido()}")
    tmp_in = "salida/_prueba_notas.txt"
    with open(tmp_in, "w", encoding="utf-8") as f:
        f.write("ACCIÓN: Llamar al cliente\nnada que ver\nACCIÓN:Cerrar la fecha\n")
    p.check("Funciona también con otro archivo (2 acciones)",
            lambda: r.fn("extraer_acciones")(tmp_in, destino) == 2
            and leido() == "1. Llamar al cliente\n2. Cerrar la fecha")
    for f in (tmp_in, destino):
        if os.path.exists(f):
            os.remove(f)


# ---------------------------------------------------------------- 19
def prueba_19(p):
    os.makedirs("salida", exist_ok=True)
    r = p.ejecutar()
    ruta = "datos/ventas.csv"
    datos = {}

    def ventas():
        if "v" not in datos:
            datos["v"] = r.fn("leer_ventas")(ruta)
        return datos["v"]
    p.check("leer_ventas devuelve 12 filas", lambda: isinstance(ventas(), list) and len(ventas()) == 12,
            lambda: f"devuelve {type(ventas()).__name__}")
    p.check("Cada fila es un diccionario con region 'Norte' en la primera",
            lambda: isinstance(ventas()[0], dict) and ventas()[0]["region"] == "Norte")
    p.check("unidades es int y precio es float",
            lambda: all(type(v["unidades"]) is int and type(v["precio"]) is float for v in ventas()),
            lambda: f"Primera fila: {ventas()[0]!r}")
    esperado = {"Norte": 1012.0, "Sur": 680.0, "Centro": 492.0, "Este": 296.0}

    def tot():
        return r.fn("total_por_region")(ventas())
    p.check("total_por_region correcto", lambda: tot() == esperado, lambda: f"devuelve {tot()!r}")
    sinteticas = [{"region": "A", "unidades": 2, "precio": 1.5}, {"region": "B", "unidades": 1, "precio": 10.0},
                  {"region": "A", "unidades": 1, "precio": 0.333}]
    p.check("total_por_region funciona con otros datos (y redondea)",
            lambda: r.fn("total_por_region")(sinteticas) == {"A": 3.33, "B": 10.0})
    destino = "salida/_prueba_ranking.csv"

    def filas():
        r.fn("guardar_ranking")({"A": 10.0, "B": 30.5, "C": 20.0}, destino)
        with open(destino, encoding="utf-8", newline="") as f:
            return list(csv.reader(f))
    p.check("guardar_ranking: cabecera region,total y orden de mayor a menor",
            lambda: [x for x in filas() if x] == [["region", "total"], ["B", "30.5"], ["C", "20.0"], ["A", "10.0"]],
            lambda: f"El CSV contiene: {filas()!r}")
    p.check("El CSV no tiene filas vacías (newline='')", lambda: all(filas()))
    if os.path.exists(destino):
        os.remove(destino)


# ---------------------------------------------------------------- 20
def _ref_ev(flujos, wacc, g):
    vp = sum(f / (1 + wacc) ** t for t, f in enumerate(flujos, start=1))
    return vp + flujos[-1] * (1 + g) / (wacc - g) / (1 + wacc) ** len(flujos)


def prueba_20(p):
    r = p.ejecutar()
    flujos = [10, 11, 12.5, 13, 14]
    p.check("descontar devuelve 5 valores y el primero ≈ 9.1743",
            lambda: len(r.fn("descontar")(flujos, 0.09)) == 5 and cerca(r.fn("descontar")(flujos, 0.09)[0], 10 / 1.09))
    p.check("descontar: el último se descuenta 5 años",
            lambda: cerca(r.fn("descontar")(flujos, 0.09)[-1], 14 / 1.09 ** 5),
            lambda: f"devuelve {r.fn('descontar')(flujos, 0.09)!r}")
    p.check("valor_terminal(14, 0.09, 0.02) -> 204", lambda: cerca(r.fn("valor_terminal")(14, 0.09, 0.02), 204))

    def lanza(w, g):
        try:
            r.fn("valor_terminal")(14, w, g)
        except ValueError:
            return True
        return False
    p.check("valor_terminal lanza ValueError si wacc <= g", lambda: lanza(0.02, 0.02) and lanza(0.01, 0.02))
    ev = _ref_ev(flujos, 0.09, 0.02)
    p.check(f"valor_empresa(flujos, 0.09, 0.02) ≈ {ev:.2f}",
            lambda: cerca(r.fn("valor_empresa")(flujos, 0.09, 0.02), ev, 1e-6),
            lambda: f"devuelve {r.fn('valor_empresa')(flujos, 0.09, 0.02)!r}")
    p.check(f"valor_equity(..., deuda_neta=40) ≈ {ev - 40:.2f}",
            lambda: cerca(r.fn("valor_equity")(flujos, 0.09, 0.02, 40), ev - 40, 1e-6))
    esperado = {(w, g): round(_ref_ev(flujos, w, g) - 40, 1) for w in (0.08, 0.10) for g in (0.01, 0.02)}
    p.check("sensibilidad con 2 WACC x 2 g -> 4 combinaciones correctas",
            lambda: r.fn("sensibilidad")(flujos, 40, [0.08, 0.10], [0.01, 0.02]) == esperado,
            lambda: f"devuelve {r.fn('sensibilidad')(flujos, 40, [0.08, 0.10], [0.01, 0.02])!r}\n"
                    f"    esperado {esperado!r}")
