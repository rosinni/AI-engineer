# Guía paso a paso: Lista de tareas CLI en Python

> Esta guía no es para copiar y pegar. Está diseñada para que tu cerebro construya conexiones duraderas: vas a **predecir, construir, probar, romper y recordar**. Si copias el código sin pensar, te llevas el archivo, pero no el aprendizaje.


##  Paso 1: explora la plantilla y define tu punto de partida

Inspecciona el repositorio antes de asumir nombres de archivos o comandos y deja un entorno limpio listo para trabajar.

1. Abre la plantilla en Codespaces o clónala.
2. Revisa los archivos existentes en el explorador o ejecuta `ls -la`.
3. Lee el `README.md` y compáralo con las instrucciones del ejercicio.
4. Anota qué archivos existen realmente; por ejemplo:
   - Si hay `main.py` en lugar de `app.py`.
   - Si no existe `test.py`.
5. Ejecuta el archivo principal encontrado para comprobar el entorno base.
6. Vacía o prepara el archivo principal para escribir la solución desde cero.

###  Predice

Antes de borrar o ejecutar nada, anota:

- Qué archivo ejecuta el proyecto según la plantilla.
- Qué ocurre si corres el archivo principal estando vacío.

###  Commit

```bash
git add .
git commit -m "Paso 1: plantilla explorada y entorno listo"
```

## Paso 2: crea la “pizarra”, el estado en memoria

Declarar dónde viven las tareas mientras el programa está ejecutándose.

###  Construye

En tu archivo principal:

```python
FILE_NAME = "todos.csv"
todos = []
```

### Reflexiona

- ¿Por qué `FILE_NAME` está en mayúsculas? Pista: es una convención para valores que no cambian.
- ¿Por qué declaramos el nombre del archivo una sola vez en lugar de escribir `todos.csv` cada vez?

###  Predice

Si apagas el programa, ¿qué pasa con lo que hay en `todos`?

###  Commit

```bash
git commit -am "Paso 2: estado en memoria"
```

##  Paso 3: `add_one_task(title)`, escribir en la pizarra

Agregar una tarea a la lista.

###  Construye una función que

- Reciba `title`.
- Quite los espacios sobrantes al inicio y al final con `.strip()`.
- Si queda vacío, no lo agregue y avise al usuario.
- Si es válido, lo agregue a `todos` y confirme.

Necesitarás:

- Una condición `if`.
- El método `.strip()`.
- El método `.append()` de las listas.

###  Prueba

Al final de tu archivo de trabajo, escribe temporalmente:

```python
# --- BANCO DE PRUEBAS TEMPORAL (lo borraremos en el Paso 9) ---
add_one_task("Llamar al proveedor")
add_one_task("   ")
print(todos)
```

###  Predice

Antes de ejecutar:

- ¿Qué imprime la última línea?
- ¿Cuántos elementos tiene `todos`?

###  Rómpelo

1. ¿Qué pasa si llamas `add_one_task()` sin argumentos?
   Lee el mensaje de error completo, de abajo hacia arriba.
2. ¿Qué ocurre con `add_one_task(5)`?
   ¿Qué falla y en qué línea?

###  Commit

```bash
git commit -am "Paso 3: add_one_task"
```

## Paso 4: `print_list()`, leer la pizarra

Mostrar las tareas con su número, empezando en 1: las personas no cuentan desde 0.

###  Construye una función que

- Si `todos` está vacía, muestre un mensaje amigable y termine.
- Si no, recorra la lista mostrando `1. Tarea`, `2. Tarea`, etc.

### Concepto clave

`enumerate(lista, start=1)` devuelve el número y el elemento a la vez.

Antes de usarlo, investiga qué devuelve:

```python
enumerate(["a", "b"], start=1)
```

Pruébalo con:

```python
list(enumerate(["a", "b"], start=1))
```

###  Predice

Con tres tareas:

- ¿Qué número tiene la última?
- ¿Qué número tendría si no usaras `start=1`?

###  Rómpelo

Cambia `start=1` por `start=0` y observa. ¿Qué experiencia tendría un coordinador de logística viendo ese listado?

###  Recupera

Sin mirar arriba:

- ¿Cómo agregaba tareas `add_one_task`?
- ¿Qué método de lista usaba?

Escríbelo en un comentario y luego compruébalo.

###  Commit

```bash
git commit -am "Paso 4: print_list"
```

## Paso 5: `delete_task(number_to_delete)`, borrar un renglón

Eliminar la tarea que el usuario ve con un número.

Aquí vive el error clásico del **desfase de uno** (**off-by-one**):

| Lo que ve el usuario | Posición en la lista |
|---:|---:|
| 1 | 0 |
| 2 | 1 |
| 3 | 2 |
| n | ? |

###  Predice

Completa `?` antes de seguir.

###  Construye una función que

- Verifique que el número esté entre `1` y `len(todos)`.
- Si no, avise y no haga nada.
- Elimine el elemento correcto con `.pop(...)`.
- Confirme qué tarea se eliminó: `.pop(...)` devuelve el elemento eliminado.

###  Prueba

```python
add_one_task("A")
add_one_task("B")
add_one_task("C")
delete_task(2)
print_list()
```

###  Predice

- ¿Qué tareas quedan?
- ¿Con qué números aparecen?

###  Rómpelo

Prueba estos casos:

```python
delete_task(0)
delete_task(99)
delete_task(-1)
```

Recuerda: en Python, `lista[-1]` es válido. ¿Tu función lo detecta?

Después elimina la tarea `1` de una lista de tres y vuelve a imprimir:

- ¿Los números se reasignan?
- ¿Por qué eso importa para el usuario?

###  Recupera

Sin mirar:

- ¿Por qué `print_list` usa `start=1`?

###  Commit

```bash
git commit -am "Paso 5: delete_task"
```

## Paso 6: pausa de recuperación

Tu cerebro consolida lo aprendido cuando tiene que ir a buscarlo, no cuando lo relee.

### Reto de 10 minutos

1. Cierra tu archivo principal.
2. Abre un archivo nuevo llamado `retos.py`.
3. Sin mirar tu código original, reescribe:
   - `add_one_task`
   - `print_list`
   - `delete_task`
4. Compara con tu versión original.
5. Marca con ✏️ lo que olvidaste.

> Lo que olvidaste es exactamente lo que debes repasar mañana.

### Semáforo intermedio

¿Cambió algún color desde el Paso 0 en:

- Listas y funciones
- Archivos y CSV
- Menús y entrada del usuario

Cuando termines, elimina `retos.py` o muévelo a una carpeta `practica/`.

## Paso 7: `save_todos()`, de la pizarra al cuaderno

Escribir las tareas en `todos.csv` para que sobrevivan al cierre del programa.

### Concepto

CSV significa **valores separados por comas**. Nuestro archivo tendrá una tarea por fila y un encabezado:

```csv
title
Llamar al proveedor
Confirmar entrega
```

###  Predice

Si una tarea es `"Llamar a Juan, confirmar entrega"`, ¿qué problema habría si guardaras el texto a mano separándolo por comas?

Piensa la respuesta antes de seguir.

###  Construye

1. Importa `csv` al inicio del archivo.
2. Abre `FILE_NAME` en modo escritura (`"w"`) con `newline=""` y `encoding="utf-8"`.
3. Crea un `csv.writer`.
4. Escribe el encabezado `["title"]`.
5. Escribe una fila por cada tarea: `[title]`.

Usa `with open(...)` para que el archivo se cierre automáticamente:

```python
import csv

with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
```

###  Prueba

1. Agrega tres tareas.
2. Ejecuta `save_todos()`.
3. Abre `todos.csv` con el editor.
4. Compara el resultado con tu predicción.

###  Rómpelo

- Guarda una tarea con coma: `Llamar a Juan, confirmar entrega`.
  ¿Cómo la protegió el módulo `csv`?
- Guarda una tarea con tilde y emoji: `Revisión urgente `.
  ¿Se guarda bien?
- Ejecuta `save_todos()` dos veces seguidas.
  ¿Se duplican las tareas o se reemplaza el contenido?
  Pista: diferencia entre el modo `"w"` y el modo `"a"`.

###  Commit

```bash
git commit -am "Paso 7: save_todos"
```

## Paso 8: `load_todos()`, del cuaderno a la pizarra

Leer `todos.csv` y reconstruir la lista en memoria.

### Trampa 1: el archivo no existe

La primera vez que alguien usa el programa, `todos.csv` todavía no existe. Python lanzará `FileNotFoundError`.

###  Provócala

1. Borra `todos.csv`.
2. Llama a una versión simple de `load_todos()`.
3. Lee el error.
4. Protege el código con:

   ```python
   try:
       # abrir y leer el archivo
       pass
   except FileNotFoundError:
       # avisar al usuario
       pass
   ```

### Trampa 2: reasignar o modificar

Compara estas dos versiones:

```python
# Versión A
def limpiar_a():
    todos = []

# Versión B
def limpiar_b():
    todos.clear()
```

###  Predice

Si `todos` tenía tres tareas:

- ¿Cuál de las dos versiones deja vacía la lista global?
- Escribe tu respuesta y razónala.
- Después compruébalo en la terminal.

> Una asignación dentro de una función crea una variable nueva y local. Un método como `.clear()` modifica el objeto que ya existe.

###  Construye `load_todos()`

- Intenta abrir `FILE_NAME` en modo lectura con `newline=""` y `encoding="utf-8"`.
- Si no existe, avisa con un mensaje amable y termina sin tocar `todos`.
- Lee las filas con `csv.DictReader(file)`.
- Usa el encabezado `title` para acceder a cada valor.
- Vacía `todos` con `.clear()` y vuelve a llenarla con los títulos leídos.
- Muestra cuántas tareas se cargaron.

###  Prueba: el ciclo completo

1. Agrega tres tareas.
2. Ejecuta `save_todos()`.
3. Reinicia el programa.
4. Llama a `load_todos()`.
5. Ejecuta `print_list()`.

¿Reaparecen tus tres tareas? 🎉

###  Recupera

- ¿Qué modo de `open` usaste para guardar?
- ¿Qué modo usaste para leer?
- ¿Qué pasaba con el modo `"w"` si el archivo ya existía?

###  Commit

```bash
git commit -am "Paso 8: load_todos"
```

## Paso 9: el menú de la terminal

Permitir que cualquier persona use la herramienta sin tocar el código.

### Limpieza inicial

Borra el banco de pruebas temporal del final del archivo.

### Interfaz objetivo

```text
===== LISTA DE TAREAS =====
1. Agregar tarea
2. Ver tareas
3. Eliminar tarea
4. Guardar tareas
5. Cargar tareas
0. Salir
Elige una opción:
```

### Flujo del programa

```text
Inicio
  → cargar tareas
  → repetir:
      mostrar menú
      leer opción
      ejecutar acción
  → salir y guardar
```

##  Construye en tres bloques

### Bloque A: `show_menu()`

Una función que solo imprime el menú.

### Bloque B: `main()`

Usa un bucle:

```python
while True:
    # código del menú
    pass
```

Al comenzar:

1. Llama a `load_todos()` para recuperar el progreso.
2. Muestra el menú y lee la opción con `input()`.
3. Según la opción:
   - `"1"`: pide el título y llama a `add_one_task`.
   - `"2"`: llama a `print_list()`.
   - `"3"`: muestra la lista, pide el número y llama a `delete_task`.
   - `"4"`: llama a `save_todos()`.
   - `"5"`: llama a `load_todos()`.
   - `"0"`: guarda y sale con `break`.
   - Cualquier otro valor: muestra “opción inválida”.

### Bloque C: punto de entrada

```python
if __name__ == "__main__":
    main()
```

### Reto de diseño

`input()` siempre devuelve texto.

- Si el usuario escribe `2`, ¿qué tipo de dato recibe `delete_task`?
- Convierte el valor con `int()`.
- Resuelve la entrada `dos` con `try / except ValueError`.

###  Predice

¿Qué hace `__name__` y por qué lo usamos?

Investígalo en tres minutos y contrasta al menos dos fuentes.

###  Rómpelo como usuario real

Prueba estos escenarios:

- Presiona Enter sin escribir nada en el menú.
- Escribe una letra cuando te pidan un número.
- Intenta eliminar una tarea cuando la lista está vacía.
- Cierra el programa con `Ctrl+C`.

Preguntas:

- ¿Se perdió algo?
- ¿Cuándo conviene guardar para evitar pérdidas?

###  Commit

```bash
git commit -am "Paso 9: menú CLI"
```

## Paso 10: prueba de integración

Ejecuta este recorrido completo, sin mirar el código, como si fueras un coordinador que nunca lo vio.

1. Inicia el programa por primera vez, sin `todos.csv`.
2. Agrega estas tres tareas:
   - `Confirmar entrega`
   - `Llamar al proveedor`
   - `Actualizar inventario`
3. Elimina la tarea `2`.
4. Mira la lista:
   - ¿Quedan las dos tareas correctas?
   - ¿Aparecen numeradas como `1` y `2`?
5. Sal del programa con la opción `0`.
6. Ábrelo otra vez:
   - ¿Siguen las dos tareas?
7. Comprueba en la terminal:
   - Que `todos.csv` se generó correctamente.
   - Que `git status` no tenga archivos temporales o rastros no deseados.

##  Autoevaluación

Marca con honestidad:

- [ ] `add_one_task(title)` agrega la tarea y rechaza títulos vacíos.
- [ ] `print_list()` muestra las tareas en orden, numeradas desde `1`.
- [ ] `delete_task(number_to_delete)` elimina la tarea correcta y valida el rango.
- [ ] `save_todos()` crea un `todos.csv` legible y reutilizable.
- [ ] `load_todos()` reconstruye la lista y no se rompe si el archivo no existe.
- [ ] Puedo agregar tantas tareas como quiera en una sola ejecución.
- [ ] Todo funciona desde la terminal con el menú.

###  Commit final y entrega

```bash
git add .
git commit -m "Proyecto completo: lista de tareas CLI"
git push
```