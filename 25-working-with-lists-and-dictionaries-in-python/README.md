# Trabajar con listas y diccionarios en Python

Cuando construyas una aplicación backend o un sistema de AI Engineering, casi nunca vas a trabajar con *un* dato. Vas a trabajar con **colecciones**:

- Una lista de mensajes de una conversación con un modelo de lenguaje.
- Un diccionario con la configuración de una API.
- Cientos de resultados de una base de datos que hay que ordenar por fecha.
- Un JSON que llega de un servicio externo y que, en Python, **es un diccionario**.

Si ya programaste en JavaScript, buenas noticias: **ya conoces estas ideas**. Las listas de Python son parecidas a los *arrays*, y los diccionarios son parecidos a los *objetos*. Lo que vas a aprender es cómo Python los expresa, qué trucos propios tiene y cuándo conviene usar cada uno.

# Listas: ordenar datos en secuencia


Una **lista** es una colección **ordenada** y **modificable** de elementos. Piensa en una lista del supermercado: tiene un orden, puedes agregar cosas, tachar otras y cambiar una por otra.

```python
frutas = ["manzana", "banana", "naranja"]
numeros = [10, 20, 30, 40]
mezcla = ["Ros", 8, True, 3.14]   # Python permite mezclar tipos
vacia = []
```

**Puente con JavaScript:**

| JavaScript | Python |
|---|---|
| `const frutas = ["manzana", "banana"]` | `frutas = ["manzana", "banana"]` |
| `frutas.length` | `len(frutas)` |
| `frutas.push("pera")` | `frutas.append("pera")` |

> ⚠️ Fíjate en el cambio: en JavaScript la longitud es una *propiedad* (`.length`); en Python es una *función* (`len()`). Es de los primeros errores que verás al cambiar de lenguaje, y es normal.

## Índices: cada elemento tiene una dirección

Cada elemento de la lista tiene una posición, y **la cuenta empieza en 0**.

```python
frutas = ["manzana", "banana", "naranja", "pera"]
#            0          1         2         3
#           -4         -3        -2        -1
```

```python
print(frutas[0])    # manzana
print(frutas[2])    # naranja
print(frutas[-1])   # pera  ← índice negativo: cuenta desde el final
```

Los **índices negativos** son un superpoder de Python. `lista[-1]` siempre es el último elemento, sin importar cuántos haya. En JavaScript tendrías que escribir `frutas[frutas.length - 1]`.

### 🔮 Predice

```python
frutas = ["manzana", "banana", "naranja", "pera"]
print(frutas[4])
```

¿Qué crees que pasa? *(Piénsalo antes de seguir.)*

**Resultado:** `IndexError: list index out of range`. Python te avisa con un error en lugar de devolver `undefined` como hace JavaScript. Esto es una ventaja: los errores **fuertes y tempranos** son más fáciles de depurar que los silenciosos.

## Slicing: cortar una lista en rebanadas

El *slicing* te permite extraer una porción de la lista con la sintaxis `[inicio:fin:paso]`.

```python
letras = ["a", "b", "c", "d", "e", "f"]

print(letras[1:4])    # ['b', 'c', 'd']
print(letras[:3])     # ['a', 'b', 'c']      (desde el principio)
print(letras[3:])     # ['d', 'e', 'f']      (hasta el final)
print(letras[::2])    # ['a', 'c', 'e']      (de dos en dos)
print(letras[::-1])   # ['f', 'e', 'd', 'c', 'b', 'a']  (invertida)
```

**Truco mental:** imagina que los índices apuntan a los *espacios entre* los elementos, no a los elementos. Así `[1:4]` significa "corta desde la línea 1 hasta la línea 4".

```
 | a | b | c | d | e | f |
 0   1   2   3   4   5   6
```

## Modificar listas

Las listas son **mutables**: puedes cambiarlas "en el lugar".

```python
tareas = ["estudiar", "cocinar"]

tareas.append("dormir")          # agrega al final
tareas.insert(1, "caminar")      # agrega en la posición 1
tareas[0] = "estudiar Python"    # reemplaza un elemento
tareas.remove("cocinar")         # elimina por valor
ultimo = tareas.pop()            # elimina y devuelve el último
```

Resumen de métodos esenciales:

| Método | Qué hace |
|---|---|
| `.append(x)` | Agrega `x` al final |
| `.insert(i, x)` | Inserta `x` en la posición `i` |
| `.extend(otra)` | Agrega todos los elementos de otra lista |
| `.remove(x)` | Elimina la primera aparición de `x` |
| `.pop(i)` | Elimina y devuelve el elemento en `i` (por defecto, el último) |
| `.index(x)` | Devuelve la posición de `x` |
| `.count(x)` | Cuenta cuántas veces aparece `x` |
| `len(lista)` | Devuelve la cantidad de elementos |

## Recorrer listas

```python
frutas = ["manzana", "banana", "naranja"]

# Forma básica
for fruta in frutas:
    print(fruta)

# Cuando necesitas también el índice
for i, fruta in enumerate(frutas):
    print(i, fruta)
```

> 💡 En Python casi nunca necesitas escribir `for (let i = 0; i < n; i++)`. Recorres **los elementos directamente**. Es más corto y tiene menos oportunidades de error.

## List comprehensions: transformar listas en una línea

Esta es una de las herramientas más "pythónicas". Sirve para **crear una lista nueva a partir de otra**.

```python
numeros = [1, 2, 3, 4, 5]

# Versión larga
cuadrados = []
for n in numeros:
    cuadrados.append(n ** 2)

# Versión comprehension
cuadrados = [n ** 2 for n in numeros]          # [1, 4, 9, 16, 25]

# Con filtro
pares = [n for n in numeros if n % 2 == 0]     # [2, 4]
```

**Puente con JavaScript:** equivale a combinar `.map()` y `.filter()`.

```javascript
const cuadrados = numeros.map(n => n ** 2);
const pares = numeros.filter(n => n % 2 === 0);
```

**Lectura en voz alta (te ayuda a entenderla):** `[n ** 2 for n in numeros]` → *"dame n al cuadrado, para cada n en numeros"*.

# Diccionarios: datos con nombre

Imagina que guardas los datos de un usuario en una lista:

```python
usuario = ["Ada", 30, "Buenos Aires", True]
```

¿Qué es `usuario[2]`? Tienes que **recordar** que la posición 2 es la ciudad. Dentro de una semana, ya no lo recordarás. Los diccionarios resuelven esto: cada dato tiene un **nombre** (clave).

```python
usuario = {
    "nombre": "Ada",
    "edad": 30,
    "ciudad": "Buenos Aires",
    "activo": True
}

print(usuario["ciudad"])   # Buenos Aires
```

Un **diccionario** es una colección de pares **clave → valor**. Piensa en una agenda de contactos: buscas por *nombre* y obtienes el *teléfono*. No te importa en qué página está.

**Puente con JavaScript:** un diccionario es muy parecido a un objeto literal, con una diferencia: en Python las claves son valores reales (normalmente *strings*) y siempre van entre comillas.

## Lista vs. diccionario: ¿cuál uso?

| Pregunta | Usa |
|---|---|
| ¿El **orden** o la **posición** es lo importante? | Lista |
| ¿Tengo muchos elementos del **mismo tipo**? | Lista |
| ¿Necesito encontrar un dato por **nombre/identificador**? | Diccionario |
| ¿Estoy describiendo **una cosa con atributos**? | Diccionario |

Y en la práctica, **se combinan**:

```python
usuarios = [
    {"nombre": "Ana", "edad": 28},
    {"nombre": "Luis", "edad": 35},
    {"nombre": "Marta", "edad": 22},
]
```

Una **lista de diccionarios** es la forma natural en que Python representa una tabla o la respuesta de una API. Si entiendes esta estructura, entiendes el 80% de los datos con los que trabajarás en backend.

## Operaciones esenciales

```python
persona = {"nombre": "Ada", "rol": "instructora"}

# Leer
persona["nombre"]                 # 'Ada'
persona.get("edad")               # None  (no da error si no existe)
persona.get("edad", "sin dato")   # 'sin dato' (valor por defecto)

# Agregar o modificar
persona["ciudad"] = "Madrid"
persona["rol"] = "engineer"

# Eliminar
del persona["ciudad"]
rol = persona.pop("rol")

# Preguntar si existe una clave
"nombre" in persona               # True
```

## Recorrer diccionarios

```python
precios = {"manzana": 120, "banana": 80, "pera": 150}

for clave in precios:                    # recorre las claves
    print(clave)

for valor in precios.values():           # recorre los valores
    print(valor)

for clave, valor in precios.items():     # recorre ambos
    print(f"{clave} cuesta {valor}")
```

`.keys()`, `.values()` e `.items()` son tus tres "lentes" para mirar un diccionario.

## Diccionarios anidados y su relación con JSON

Los diccionarios pueden contener otros diccionarios y listas:

```python
respuesta_api = {
    "estado": "ok",
    "usuario": {
        "nombre": "Ana",
        "intereses": ["python", "datos", "ia"]
    }
}

print(respuesta_api["usuario"]["nombre"])          # Ana
print(respuesta_api["usuario"]["intereses"][0])    # python
```

Para navegar estructuras anidadas, **lee de izquierda a derecha, un paso a la vez**: *"de la respuesta, tomo `usuario`; de ahí, tomo `intereses`; de ahí, el elemento 0"*.

> **Conexión con tu futuro profesional:** el formato **JSON**, que usan casi todas las APIs (incluidas las de modelos de IA), se convierte en Python en **diccionarios y listas**. Los mensajes que le envías a un modelo de lenguaje son, literalmente, una lista de diccionarios:
>
> ```python
> mensajes = [
>     {"role": "system", "content": "Eres un asistente útil."},
>     {"role": "user", "content": "Explícame qué es una lista."},
> ]
> ```
>
> Lo que aprendes hoy es lo que escribirás mañana al construir tus apps de IA.

## Dictionary comprehensions

Igual que con las listas, puedes construir diccionarios en una línea:

```python
numeros = [1, 2, 3, 4]
cuadrados = {n: n ** 2 for n in numeros}
# {1: 1, 2: 4, 3: 9, 4: 16}
```


# Ordenar y buscar: hacerlo rápido

Ya sabes guardar datos. Ahora viene la pregunta de un buen programador: **¿cómo los encuentro y los ordeno de forma eficiente?**

## 3.1 Ordenar en Python: `sort()` vs. `sorted()`

```python
numeros = [5, 2, 9, 1]

sorted(numeros)    # [1, 2, 5, 9] → devuelve una lista NUEVA
numeros            # [5, 2, 9, 1] → la original no cambió

numeros.sort()     # modifica la lista original (devuelve None)
numeros            # [1, 2, 5, 9]
```

| | `sorted(lista)` | `lista.sort()` |
|---|---|---|
| ¿Modifica la original? | No | Sí |
| ¿Qué devuelve? | Una lista nueva | `None` |
| ¿Funciona con otras colecciones? | Sí (tuplas, sets, etc.) | Solo listas |

> ⚠️ **Error muy común:** escribir `numeros = numeros.sort()` deja `numeros` en `None`. Recuerda: lo que **modifica en el lugar no devuelve nada**.

Opciones útiles:

```python
sorted(numeros, reverse=True)   # de mayor a menor
```


### Tabla de errores frecuentes (tus "antídotos")

| Error | Causa | Solución |
|---|---|---|
| `IndexError` | Índice fuera de rango | Revisa `len()`; recuerda que empieza en 0 |
| `KeyError` | Clave inexistente | Usa `.get()` o verifica con `in` |
| `lista = lista.sort()` → `None` | `.sort()` no devuelve nada | Usa `sorted()` o llama a `.sort()` sin asignar |
| Cambiar `b` cambia `a` | `b = a` no copia | Usa `.copy()` |
| Modificar una lista mientras la recorres | Los índices se desplazan | Construye una lista nueva (comprehension) |


> **Recuerda:** no se trata de memorizar métodos. Se trata de desarrollar una intuición: *"¿cómo organizo estos datos para que mi programa pueda usarlos de la forma más simple y rápida?"* Esa pregunta es el corazón de la programación.