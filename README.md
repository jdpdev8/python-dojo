# Dojo de Python · fundamentos con autocorrección

20 ejercicios para aprender Python desde cero. Cada ejercicio es un archivo `.py` que trae arriba la explicación del tema y el enunciado. Tú escribes el código debajo y un corrector lo prueba con varios datos y te dice qué está bien y qué falla.

No necesitas saber nada de antemano. Haz los ejercicios en orden: cada uno usa lo de los anteriores.

## 1. Instalar lo necesario (una sola vez)

Solo necesitas **Python** y la **extensión de Python para VS Code**. El dojo no usa ninguna librería externa: no hay que instalar nada con `pip`.

**¿Ya tienes Python?** Abre una terminal en VS Code (menú *Terminal → New Terminal*) y escribe:

```
python --version
```

- Si ves `Python 3.8` o superior, ya lo tienes (cuanto más reciente, mejor). Salta al paso de la extensión.
- Si se abre la Microsoft Store o sale un error, no lo tienes (Windows trae un "atajo" que manda a la Store).

**Instalar Python**

1. Descarga la última versión estable desde https://www.python.org/downloads/
2. Al ejecutar el instalador, **marca la casilla "Add python.exe to PATH"** (abajo, en la primera pantalla). Es el paso que más se olvida.
3. Pulsa *Install Now*.
4. **Cierra y vuelve a abrir VS Code** y repite `python --version` para comprobarlo.

**Extensión de Python para VS Code**

1. Abre la carpeta del dojo en VS Code: *File → Open Folder…*
2. VS Code te propondrá instalar la extensión recomendada **Python** (de Microsoft). Acepta. Si no te sale, búscala en la barra de Extensiones (`Ctrl+Shift+X`).
3. Abre cualquier ejercicio. Si abajo a la derecha te pide elegir intérprete, elige el Python que acabas de instalar (`Ctrl+Shift+P` → *Python: Select Interpreter*).

Para este dojo vale la terminal por defecto (PowerShell). No hace falta Git Bash.

## 2. Cómo se trabaja

1. Abre `ejercicios/01_hola_mundo.py`.
2. Lee la explicación y el enunciado (el bloque de texto de arriba).
3. Escribe tu código debajo de `# ---- TU CÓDIGO AQUÍ ----`.
4. **Ejecuta** el archivo para ver qué hace: botón **▶** arriba a la derecha.
5. **Corrige** con **`Ctrl+Shift+B`** (con el ejercicio abierto), o en la terminal:

```
python dojo.py comprobar 1
```

Importante: abre en VS Code la **carpeta del dojo entera** (no un ejercicio suelto), porque los ejercicios 18 y 19 leen archivos de `datos/` con rutas que parten de ahí.

## 3. Comandos

| Comando | Qué hace |
|---|---|
| `python dojo.py lista` | Ejercicios y progreso (✔ superado) |
| `python dojo.py comprobar 3` | Corrige el ejercicio 3 |
| `python dojo.py pista 3` | Una pista |
| `python dojo.py solucion 3` | Una solución posible (pide confirmación) |
| `python dojo.py reiniciar 3` | Deja el ejercicio como al principio; tu versión se guarda en `ejercicios/copias/` |

Si `python` no funciona pero `py` sí, usa `py dojo.py ...` y, para el atajo `Ctrl+Shift+B`, cambia `"command": "python"` por `"command": "py"` en `.vscode/tasks.json`.

## 4. Ejercicios

| # | Tema | Contexto |
|---|---|---|
| 01 | print() y comentarios | — |
| 02 | Variables y operaciones | ventas, costes, margen |
| 03 | Tipos y conversiones | precios en texto |
| 04 | Strings | limpiar el nombre de un cliente |
| 05 | f-strings y formato de números | formato español 1.234,56 y % |
| 06 | input() | pedir datos al usuario |
| 07 | if / elif / else | apalancamiento deuda neta / EBITDA |
| 08 | and, or, not | acceso a un concierto |
| 09 | Listas | lista de la compra y gastos |
| 10 | Bucle for | ventas mensuales acumuladas |
| 11 | range() y while | tabla de multiplicar; duplicar una inversión |
| 12 | Diccionarios | ficha de contacto; contar palabras |
| 13 | Listas de diccionarios | tabla de empresas: filtros, máximos, márgenes |
| 14 | Funciones | print frente a return |
| 15 | Parámetros por defecto | valor futuro, CAGR, múltiplos |
| 16 | List comprehensions | medias, IVA, crecimientos |
| 17 | Errores: try / except / raise | convertir "1.234,5" a número |
| 18 | Archivos de texto | extraer acciones de unas notas de reunión |
| 19 | CSV y módulos | ventas por región, como una tabla dinámica |
| 20 | Proyecto final | mini DCF con tabla de sensibilidad |

## 5. Si algo falla

- **"Tu programa da un error"**: lee la línea que indica el corrector y el consejo. Los mensajes de error de Python se leen de abajo arriba.
- **"Ha tardado más de 10 segundos"**: casi seguro un `while` que nunca termina. En la terminal, `Ctrl+C` para un programa colgado.
- **`FileNotFoundError` en los ejercicios 18 y 19**: estás ejecutando desde otra carpeta. Abre la carpeta del dojo en VS Code.
- **El corrector no ve tus cambios**: guarda el archivo (`Ctrl+S`). El atajo `Ctrl+Shift+B` ya guarda antes de corregir; el comando escrito en la terminal, no.

La carpeta `_dojo/` contiene el corrector, las plantillas y las soluciones. No hace falta abrirla (y `pruebas.py` destripa lo que se espera de cada ejercicio).
