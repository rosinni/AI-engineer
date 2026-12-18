# Working with Files in Python: guardar y leer datos que sobreviven a tu programa

Al terminar este artículo vas a poder:

- Explicar por qué los archivos son necesarios y qué significa que un dato sea «persistente».
- Abrir, leer y escribir archivos de texto con `open()` y la sentencia `with`.
- Elegir el modo correcto (`r`, `w`, `a`) sin borrar datos por accidente.
- Manejar errores típicos como `FileNotFoundError`.
- Trabajar con rutas usando `pathlib`.
- Guardar y cargar datos estructurados en formato CSV y JSON.

## 1. El problema: la memoria se borra

Imagina que escribes un programa de lista de tareas. El usuario agrega tres tareas, cierra el programa, lo vuelve a abrir… y la lista está vacía.

```python
tareas = []
tareas.append("Estudiar Python")
tareas.append("Hacer ejercicio")
print(tareas)
```

Las variables viven en la memoria RAM, que es temporal: cuando el programa termina, todo desaparece. Es como escribir en una pizarra y borrarla al salir del aula. Los archivos viven en el disco. Son el cuaderno donde anotas lo que no quieres perder. Guardar datos en un archivo para recuperarlos después se llama **persistencia**.

> **Idea clave:** variables = memoria temporal. Archivos = memoria permanente.

## 2. Un modelo mental: abrir, usar, cerrar

Trabajar con un archivo se parece a usar un libro de la biblioteca:

1. Abres el libro (le pides a Python acceso al archivo).
2. Lees o escribes en él.
3. Lo cierras y lo devuelves (liberas el recurso).

Olvidar el paso 3 puede dejar datos sin guardar o archivos bloqueados. Por eso Python nos da una herramienta que lo hace automáticamente, que veremos en un momento.

## 3. Tu primer archivo: escribir texto

```python
archivo = open("notas.txt", "w")
archivo.write("Hola, archivo!\n")
archivo.write("Esta es mi segunda línea.\n")
archivo.close()
```

Qué pasó aquí:

- `open("notas.txt", "w")` abre el archivo `notas.txt` en modo escritura (`w = write`). Si no existe, lo crea.
- `write()` escribe texto. No agrega saltos de línea solos: tú pones el `\n`.
- `close()` cierra el archivo y asegura que todo se guardó.

Ejecuta el código y busca `notas.txt` en la carpeta de tu proyecto. Ábrelo con tu editor: ahí están tus líneas.

## 4. La forma correcta: la sentencia `with`

Si ocurre un error entre `open()` y `close()`, el archivo puede quedar abierto. La solución profesional es `with`:

```python
with open("notas.txt", "w") as archivo:
    archivo.write("Hola, archivo!\n")
    archivo.write("Esta es mi segunda línea.\n")

# Aquí el archivo ya está cerrado automáticamente
```

El bloque `with` garantiza que el archivo se cierre al salir del bloque, incluso si hubo un error. Úsalo siempre. Con él, casi nunca vas a escribir `close()` a mano.

## 5. Leer archivos

Supongamos que `notas.txt` tiene dos líneas. Python ofrece varias formas de leerlo:

```python
# Todo el contenido como un solo string
with open("notas.txt", "r") as archivo:
    contenido = archivo.read()
print(contenido)

# Todas las líneas como una lista de strings
with open("notas.txt", "r") as archivo:
    lineas = archivo.readlines()
print(lineas)  # ['Hola, archivo!\n', 'Esta es mi segunda línea.\n']

# Línea por línea (la forma más recomendada)
with open("notas.txt", "r") as archivo:
    for linea in archivo:
        print(linea.strip())
```

Fíjate en `strip()`: cada línea trae un `\n` al final, y `strip()` lo elimina para que `print` no deje líneas en blanco de más.

### ¿Cuál elegir?

| Método | Cuándo usarlo |
| --- | --- |
| `read()` | Archivos pequeños, cuando quieres todo el texto junto |
| `readlines()` | Cuando necesitas la lista completa de líneas |
| `for linea in archivo` | Archivos grandes o cuando procesas línea por línea (usa menos memoria) |

## 6. Los modos de apertura

El segundo argumento de `open()` decide qué puedes hacer. Aquí está la parte donde más datos se pierden por error:

| Modo | Significado | Si el archivo existe | Si no existe |
| --- | --- | --- | --- |
| `"r"` | Leer (`read`), es el modo por defecto | Lo lee | Error |
| `"w"` | Escribir (`write`) | Borra todo su contenido | Lo crea |
| `"a"` | Agregar al final (`append`) | Conserva y agrega | Lo crea |

> ⚠️ **Cuidado:** abrir con `"w"` un archivo que ya tiene datos lo vacía al instante, antes siquiera de que escribas algo. Si quieres añadir contenido sin perder lo anterior, usa `"a"`.

```python
# Agregar una nueva línea sin borrar las anteriores
with open("notas.txt", "a") as archivo:
    archivo.write("Una tercera línea.\n")
```

### Mini-reto 1

Escribe un programa que le pida al usuario una frase con `input()` y la agregue al final de un archivo `diario.txt`. Ejecútalo tres veces y verifica que las tres frases queden guardadas.

## 7. Cuando el archivo no existe: manejo de errores

Probemos abrir un archivo que no existe:

```python
with open("no_existe.txt", "r") as archivo:
    print(archivo.read())
```

Python responde con `FileNotFoundError`. Esto es normal: tu programa no puede adivinar qué archivos hay en el disco. Lo manejamos con `try/except`:

```python
try:
    with open("no_existe.txt", "r") as archivo:
        print(archivo.read())
except FileNotFoundError:
    print("El archivo no existe todavía.")
```

Este patrón es muy útil en programas que cargan datos al iniciar: la primera vez el archivo no existe, y eso no debería romper el programa. Simplemente empiezas con datos vacíos.

```python
def cargar_tareas():
    try:
        with open("tareas.txt", "r") as archivo:
            return [linea.strip() for linea in archivo]
    except FileNotFoundError:
        return []
```

## 8. Codificación de caracteres: el detalle de las tildes

Si escribes en español, tendrás tildes y eñes. Para evitar problemas entre sistemas operativos, indica la codificación explícitamente:

```python
with open("saludo.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Canción, niño, mañana\n")
```

Usa `encoding="utf-8"` al leer y al escribir. Así evitas esos caracteres raros (como `Ã±`) que aparecen cuando se lee con una codificación distinta a la usada para guardar.

## 9. Rutas: dónde vive tu archivo

Hasta ahora usamos solo el nombre del archivo, y Python lo busca en el directorio de trabajo actual, que no siempre es donde crees. Para trabajar con rutas de forma segura, Python tiene el módulo `pathlib`:

```python
from pathlib import Path

ruta = Path("datos") / "notas.txt"   # el operador / une partes de la ruta
print(ruta)                          # datos/notas.txt (en Windows: datos\notas.txt)

print(ruta.exists())   # ¿existe el archivo?
print(ruta.name)       # notas.txt
print(ruta.suffix)     # .txt
```

### Ventajas de `pathlib`

- Funciona igual en Windows, macOS y Linux (no te preocupas por `/` vs `\`).
- Permite preguntar si un archivo existe antes de abrirlo.
- Se puede usar directamente con `open()`.

Para crear una carpeta antes de escribir en ella:

```python
from pathlib import Path

carpeta = Path("datos")
carpeta.mkdir(exist_ok=True)   # no falla si ya existe

with open(carpeta / "notas.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Guardado dentro de una carpeta\n")
```

## 10. Más allá del texto plano: datos estructurados

Guardar líneas de texto sirve para cosas simples. Pero ¿cómo guardas una lista de tareas donde cada una tiene título, prioridad y estado? Necesitas un formato. Veamos los dos más comunes.

### 10.1 CSV: datos en forma de tabla

CSV (Comma-Separated Values) guarda una tabla como texto, con valores separados por comas. Es lo que exporta una hoja de cálculo.

```text
titulo,prioridad,completada
Estudiar Python,alta,False
Hacer ejercicio,media,True
```

Python incluye el módulo `csv`:

```python
import csv

tareas = [
    {"titulo": "Estudiar Python", "prioridad": "alta", "completada": False},
    {"titulo": "Hacer ejercicio", "prioridad": "media", "completada": True},
]

# Escribir
with open("tareas.csv", "w", newline="", encoding="utf-8") as archivo:
    campos = ["titulo", "prioridad", "completada"]
    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(tareas)

# Leer
with open("tareas.csv", "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        print(fila["titulo"], "-", fila["prioridad"])
```

**Dos detalles importantes:**

- `newline=""` al escribir evita líneas en blanco extra en Windows.
- Todo lo que lees de un CSV llega como texto. El valor `completada` será el string `"False"`, no el booleano `False`. Si necesitas números o booleanos, tienes que convertirlos tú.

Usa `csv` en lugar de armar el texto a mano con `split(",")`: si un título contiene una coma (por ejemplo, `"Comprar pan, leche"`), el módulo sabe manejarla correctamente.

### 10.2 JSON: datos anidados

JSON (JavaScript Object Notation) se parece mucho a los diccionarios y listas de Python, y es el formato estándar para intercambiar datos entre aplicaciones y APIs.

```python
import json

datos = {
    "usuario": "Ana",
    "tareas": [
        {"titulo": "Estudiar Python", "completada": False},
        {"titulo": "Hacer ejercicio", "completada": True},
    ],
}

# Guardar
with open("datos.json", "w", encoding="utf-8") as archivo:
    json.dump(datos, archivo, indent=4, ensure_ascii=False)

# Cargar
with open("datos.json", "r", encoding="utf-8") as archivo:
    recuperados = json.load(archivo)

print(recuperados["tareas"][0]["titulo"])  # Estudiar Python
```

- `json.dump()` convierte un objeto Python en JSON y lo escribe en el archivo.
- `json.load()` hace el camino inverso.
- `indent=4` hace el archivo legible para humanos.
- `ensure_ascii=False` conserva las tildes en lugar de convertirlas a códigos.

A diferencia del CSV, JSON conserva los tipos: los números, booleanos, listas y diccionarios vuelven tal como los guardaste.

### ¿CSV o JSON?

| Situación | Formato recomendado |
| --- | --- |
| Datos planos, tipo tabla; se abrirán en una hoja de cálculo | CSV |
| Datos anidados (listas dentro de diccionarios) | JSON |
| Intercambio con APIs o aplicaciones web | JSON |
| Configuración de un programa | JSON |

## 11. Ejemplo integrador: una lista de tareas persistente

Juntemos todo en un programa pequeño que guarda sus datos entre ejecuciones:

```python
import json
from pathlib import Path

ARCHIVO = Path("tareas.json")


def cargar_tareas():
    if not ARCHIVO.exists():
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_tareas(tareas):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=4, ensure_ascii=False)


def agregar_tarea(tareas, titulo):
    tareas.append({"titulo": titulo, "completada": False})
    guardar_tareas(tareas)


def mostrar_tareas(tareas):
    if not tareas:
        print("No hay tareas.")
    for i, tarea in enumerate(tareas, start=1):
        estado = "✔" if tarea["completada"] else " "
        print(f"{i}. [{estado}] {tarea['titulo']}")


tareas = cargar_tareas()
agregar_tarea(tareas, input("Nueva tarea: "))
mostrar_tareas(tareas)
```

Ejecútalo varias veces. Cada vez que lo abras, tus tareas anteriores seguirán ahí. Observa la estructura: cargar al inicio, modificar en memoria, guardar al cambiar. Es un patrón que vas a repetir en muchísimos proyectos.

## Errores comunes (y cómo evitarlos)

| Error | Causa | Solución |
| --- | --- | --- |
| `FileNotFoundError` | Modo `"r"` con un archivo que no existe, o ruta equivocada | `try/except` o verificar con `Path.exists()` |
| Perdí todos mis datos | Abriste con `"w"` en vez de `"a"` | Revisa el modo antes de ejecutar |
| Las líneas salen pegadas | Olvidaste el `\n` en `write()` | Agrega `\n` al final de cada línea |
| Líneas en blanco extra al imprimir | Cada línea trae un `\n` | Usa `.strip()` |
| Caracteres raros (`Ã±`) | Codificación distinta | Usa `encoding="utf-8"` siempre |
| `json.JSONDecodeError` | El archivo está vacío o mal formado | Verifica el contenido o captura la excepción |
| Números leídos de un CSV no suman | Llegan como texto | Convierte con `int()` o `float()` |