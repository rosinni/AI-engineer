# Organizar el código con funciones y diccionarios

> **Idea central:** un programa que crece sin estructura se vuelve imposible de leer, de probar y de cambiar. Las **funciones** te permiten empaquetar *acciones*; los **diccionarios** te permiten empaquetar *datos*. Juntos son la base con la que se construye casi todo el backend en Python, incluidas las apps de AI Engineering.

Al final de este módulo vas a poder:

- Escribir funciones con parámetros, valores por defecto y `return`.
- Entender qué pasa con las variables *dentro* y *fuera* de una función (scope).
- Usar diccionarios para representar registros reales (un usuario, un producto, un mensaje a un modelo de IA).
- Combinar ambos: funciones que reciben y devuelven diccionarios.
- Aplicar las mejores prácticas de Python para que tu código lo pueda leer otra persona (o tú dentro de tres meses).


## El problema que resuelven las funciones

Imagina que necesitas saludar a tres usuarios:

```python
print("Hola, " + "Ana" + "! Bienvenida a la plataforma.")
print("Hola, " + "Luis" + "! Bienvenido a la plataforma.")
print("Hola, " + "Sofía" + "! Bienvenida a la plataforma.")
```

Funciona, pero hay un problema: si mañana cambia el mensaje, tienes que modificar **tres líneas**. En un proyecto real serían trescientas.

Con una función:

```python
def saludar(nombre):
    print(f"Hola, {nombre}! Bienvenido/a a la plataforma.")

saludar("Ana")
saludar("Luis")
saludar("Sofía")
```

Ahora el mensaje vive en **un solo lugar**. Este principio tiene nombre: **DRY** (*Don't Repeat Yourself*, no te repitas).

## Anatomía de una función

```python
def calcular_total(precio, cantidad, descuento=0):
    """Calcula el total de una compra aplicando un descuento opcional."""
    subtotal = precio * cantidad
    total = subtotal - (subtotal * descuento)
    return total
```

Pieza por pieza:

| Parte | Ejemplo | Para qué sirve |
|---|---|---|
| `def` | `def` | Palabra reservada que *define* la función |
| Nombre | `calcular_total` | Debe describir **qué hace** (verbo + objeto) |
| Parámetros | `precio, cantidad` | Los datos de entrada que la función necesita |
| Valor por defecto | `descuento=0` | Si no lo pasas, se usa este valor |
| Docstring | `"""..."""` | Documentación: qué hace la función |
| Cuerpo | las líneas indentadas | Lo que ejecuta (¡la indentación es obligatoria en Python!) |
| `return` | `return total` | El resultado que la función entrega |

### Llamar a la función

```python
calcular_total(100, 3)                  # 300  (sin descuento)
calcular_total(100, 3, 0.1)             # 270.0
calcular_total(precio=100, cantidad=3, descuento=0.1)  # igual, pero más legible
```

### `print` no es `return`

Este es el error número uno de quienes empiezan:

```python
def sumar_print(a, b):
    print(a + b)       # muestra el resultado, pero no lo entrega

def sumar_return(a, b):
    return a + b       # entrega el resultado para que lo uses

x = sumar_print(2, 3)   # imprime 5, pero x vale None
y = sumar_return(2, 3)  # y vale 5
```

- `print` **le habla a la persona** que mira la pantalla.
- `return` **le habla al resto del programa**.

Si quieres reutilizar el resultado (guardarlo, sumarlo, enviarlo a una API), necesitas `return`.

### Si vienes de JavaScript

| JavaScript | Python |
|---|---|
| `function saludar(nombre) { ... }` | `def saludar(nombre):` |
| Llaves `{ }` delimitan el bloque | La **indentación** delimita el bloque |
| `const total = (p, c) => p * c` | `total = lambda p, c: p * c` (se usa menos) |
| `function f(x = 5)` | `def f(x=5):` |
| Retorna `undefined` si no hay `return` | Retorna `None` si no hay `return` |


## Scope: ¿quién ve a quién?

Las variables creadas **dentro** de una función solo existen dentro de ella.

```python
def calcular_iva(precio):
    iva = precio * 0.21
    return iva

calcular_iva(100)
print(iva)   # NameError: name 'iva' is not defined
```

> 🧠 **Analogía:** la función es una **habitación con la puerta cerrada**. Lo que pasa adentro (las variables locales) no se ve desde afuera. Lo único que sale es lo que pasas por la puerta con `return`.

Esto es una **ventaja**, no una limitación: cada función es una pieza aislada que puedes probar y modificar sin romper el resto.


## La combinación poderosa: funciones + diccionarios

Aquí es donde el módulo cobra sentido. Fíjate en la diferencia:

**Sin estructura (frágil):**

```python
def crear_mensaje(rol, contenido, modelo, temperatura):
    ...
```

Cuatro parámetros sueltos, y mañana serán ocho.

**Con diccionarios (escalable):**

```python
def crear_mensaje(rol, contenido):
    return {"role": rol, "content": contenido}

def construir_conversacion(sistema, pregunta):
    return [
        crear_mensaje("system", sistema),
        crear_mensaje("user", pregunta),
    ]

conversacion = construir_conversacion(
    "Eres un tutor de Python paciente.",
    "¿Qué es una función?"
)
```

Este es **exactamente** el formato de mensajes que usan las APIs de modelos de lenguaje. Lo que aprendes hoy lo vas a usar en tus primeras integraciones con IA.

### Patrón útil: diccionario como "menú de acciones"

```python
def sumar(a, b):  return a + b
def restar(a, b): return a - b
def multiplicar(a, b): return a * b

operaciones = {
    "sumar": sumar,
    "restar": restar,
    "multiplicar": multiplicar,
}

accion = "restar"
resultado = operaciones[accion](10, 4)   # 6
```

Sin un solo `if/elif`, elegiste qué función ejecutar según un dato. Este patrón se usa mucho para despachar comandos, rutas y herramientas que un agente de IA puede invocar.

### Funciones que reciben flexibilidad: `*args` y `**kwargs`

```python
def registrar(evento, **detalles):
    print(evento, detalles)

registrar("login", usuario="ana", ip="10.0.0.1")
# login {'usuario': 'ana', 'ip': '10.0.0.1'}
```

`**kwargs` recoge cualquier argumento con nombre **como un diccionario**. Por eso estos dos temas viajan juntos en el módulo.



##  Mejores prácticas (tu guía para el último Practice)

Escribir código que funciona es el primer nivel. Escribir código que **otros entienden** es el segundo. Estas son las reglas que más impacto tienen:

### 1. Nombres que cuentan una historia

```python
# ❌
def f(x, y): return x * y

# ✅
def calcular_area_rectangulo(base, altura):
    return base * altura
```

Convención de Python (PEP 8): `snake_case` para funciones y variables, `PascalCase` para clases, `MAYUSCULAS` para constantes.

### 2. Una función, una responsabilidad

Si para describir lo que hace tu función necesitas usar la palabra **"y"**, probablemente son dos funciones.

```python
# ❌ valida Y guarda Y envía el correo
def procesar_usuario(datos): ...

# ✅
def validar_usuario(datos): ...
def guardar_usuario(datos): ...
def enviar_bienvenida(usuario): ...
```

### 3. Documenta con docstrings

```python
def convertir_a_celsius(fahrenheit):
    """Convierte grados Fahrenheit a Celsius y devuelve un float."""
    return (fahrenheit - 32) * 5 / 9
```


### 4. Prefiere funciones sin efectos secundarios

Una función que **recibe datos y devuelve un resultado** (sin modificar variables externas) es más fácil de probar y de entender. Evita depender de variables globales.

### 5. Usa f-strings

```python
f"El total de {nombre} es ${total:.2f}"
```

Más legible que concatenar con `+`.

## Errores comunes (y cómo reconocerlos)

| Síntoma | Causa probable |
|---|---|
| `IndentationError` | Mezclaste espacios y tabs, o falta indentar el cuerpo |
| La función "no devuelve nada" (`None`) | Usaste `print` en lugar de `return` |
| `NameError` dentro de la función | La variable vive en otro scope |
| `TypeError: missing 1 required positional argument` | Llamaste la función con menos argumentos de los que pide |
| `KeyError` en un diccionario | La clave no existe; usa `.get()` o verifica con `in` |
| La lista "recuerda" datos de llamadas anteriores | Valor por defecto mutable |

> 🧠 **Tip de aprendizaje:** un error no es un fracaso, es el intérprete diciéndote exactamente dónde mirar. Aprende a **leer el mensaje de error de abajo hacia arriba**: la última línea te dice *qué* pasó, las anteriores *dónde*.


- Una **función** empaqueta una acción reutilizable; un **diccionario** empaqueta datos con nombre.
- `return` entrega resultados; `print` solo los muestra.
- Las variables locales viven dentro de la función (**scope**).
- Combinar ambos te permite modelar datos reales y construir flujos limpios, como los mensajes de una API de IA.
- Las buenas prácticas (nombres claros, una responsabilidad, docstrings, type hints, evitar defaults mutables) convierten código que *funciona* en código que *se mantiene*.