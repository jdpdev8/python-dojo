"""Lista de ejercicios del dojo y sus pistas."""

EJERCICIOS = [
    ("01", "01_hola_mundo.py", "Hola, Python: print() y comentarios",
     "print(\"texto\") muestra texto. Para la cuenta, escribe print(2 + 3 * 4) sin comillas: "
     "si va entre comillas, Python lo trata como texto y no calcula."),
    ("02", "02_variables.py", "Variables y operaciones",
     "Primero crea las variables (ventas = 1200...). Luego: beneficio = ventas - costes. "
     "Así, si cambian los datos, el resultado se recalcula solo."),
    ("03", "03_tipos.py", "Tipos de datos y conversiones",
     "precio = float(precio_texto). Para es_caro escribe la comparación: es_caro = total > 50. "
     "Para frase: \"Total: \" + str(total_redondeado)."),
    ("04", "04_textos.py", "Trabajar con textos (strings)",
     "Guarda cada resultado en su variable: limpio = cliente.strip(). "
     "nombre_bonito.split() devuelve una lista; su primer elemento es [0]."),
    ("05", "05_fstrings.py", "f-strings y formato de números",
     "f\"{valor:,.2f}\" para miles y decimales, f\"{margen:.1%}\" para porcentaje. "
     "Para texto_es encadena los tres replace del ejemplo, en ese orden."),
    ("06", "06_input.py", "Pedir datos al usuario con input()",
     "edad = int(input(\"¿Cuántos años tienes? \")). En el f-string puedes operar: {edad + 1}. "
     "Para el IVA: {precio * 1.21:.2f}."),
    ("07", "07_condicionales.py", "Tomar decisiones: if, elif, else",
     "Primero el if del EBITDA <= 0; el resto va en el else. Dentro, otro if/elif/else para la "
     "clasificación. Para incluir el 4 en «moderado», usa <= 4."),
    ("08", "08_logica.py", "Lógica: and, or, not",
     "tiene_entrada = input(...).strip().lower() == \"s\" ya da True o False. "
     "La condición final: tiene_entrada and (edad >= 18 or con_adulto)."),
    ("09", "09_listas.py", "Listas",
     "compra.append(\"café\"), compra.insert(0, \"agua\"), compra.remove(\"leche\"). "
     "Para tres_mayores: ordena de mayor a menor y quédate con [0:3]."),
    ("10", "10_bucle_for.py", "Repetir con el bucle for",
     "Antes del bucle: total = 0 y acumulado = []. Dentro: total += venta y "
     "acumulado.append(total). Para contar, un if dentro del for."),
    ("11", "11_range_while.py", "range() y el bucle while",
     "range(1, 11) va del 1 al 10. En el while: capital = capital * (1 + tasa) y anios += 1; "
     "la condición es capital < 2000."),
    ("12", "12_diccionarios.py", "Diccionarios",
     "Para contar: conteo[palabra] = conteo.get(palabra, 0) + 1. Para la más repetida, recorre "
     "conteo.items() y quédate con la palabra cuyo número sea mayor."),
    ("13", "13_lista_diccionarios.py", "Listas de diccionarios: una «tabla» de datos",
     "Un solo for e in empresas te sirve para todo: e[\"nombre\"], e[\"ventas\"]... "
     "Para el máximo guarda la fila entera y al final coge su [\"nombre\"]."),
    ("14", "14_funciones.py", "Funciones",
     "Cambia pass por return <lo que tenga que devolver>. Ejemplo: return f\"Hola, {nombre}!\". "
     "es_par: return n % 2 == 0."),
    ("15", "15_funciones_finanzas.py", "Funciones con valores por defecto",
     "Para multiplo: if ebitda <= 0: return None, y después el return normal. "
     "En resumen_inversion llama a valor_futuro(capital, tasa, anios) y usa {tasa:.1%}."),
    ("16", "16_comprensiones.py", "Funciones con listas y list comprehensions",
     "[x for x in numeros if x > umbral]. Para crecimientos: "
     "[round(serie[i] / serie[i - 1] - 1, 3) for i in range(1, len(serie))]."),
    ("17", "17_errores.py", "Errores y excepciones: try / except / raise",
     "a_numero: texto.strip().replace(\".\", \"\").replace(\",\", \".\") y después "
     "try: return float(...)  except ValueError: return None."),
    ("18", "18_archivos.py", "Leer y escribir archivos de texto",
     "Línea vacía: if linea.strip(): ... Compara en minúsculas: palabra.lower() in linea.lower(). "
     "Para escribir: with open(ruta_salida, \"w\", encoding=\"utf-8\") as f: f.write(...)"),
    ("19", "19_csv.py", "Archivos CSV y módulos",
     "for fila in csv.DictReader(f): convierte fila[\"unidades\"] = int(...) y guárdala en una lista. "
     "Agrupa con totales[region] = totales.get(region, 0) + importe."),
    ("20", "20_proyecto_dcf.py", "Proyecto final: mini DCF",
     "descontar: [f / (1 + wacc) ** t for t, f in enumerate(flujos, start=1)]. "
     "valor_empresa: suma de descontar(...) + valor_terminal(flujos[-1], ...) / (1 + wacc) ** len(flujos)."),
]
