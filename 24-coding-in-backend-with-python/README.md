# Coding in Backend with Python

Cuando entras a una app, haces login, ves tu perfil o pagas algo, tu pantalla (el *frontend*) no hace todo el trabajo. Detrás hay un programa que **recibe tu pedido, toma decisiones y responde**. Ese programa es el **backend**.

Ejemplos de decisiones que toma un backend:

- ¿La contraseña es correcta? Si sí, te deja entrar; si no, te muestra un error.
- ¿Hay stock de este producto? Si sí, confirma la compra; si no, avisa.
- ¿Este usuario es mayor de edad? Si sí, muestra el contenido; si no, lo bloquea.

Para que un programa pueda hacer todo esto necesitamos dos habilidades base, que son justo las dos lecturas de este módulo:

1. **Aprender a programar con Python**: darle instrucciones a la computadora.
2. **Condiciones lógicas**: enseñarle a *decidir* según la situación.

Python es un lenguaje muy usado en backend porque su sintaxis es limpia y se parece bastante a leer inglés. Eso nos permite concentrarnos en **pensar** y no en pelear con símbolos raros.


## Aprendiendo a programar con Python

Programar es escribir **instrucciones claras, en orden, para que una computadora las ejecute**. Una buena analogía es una receta de cocina: la computadora es un cocinero que hace exactamente lo que dice la receta, ni más ni menos. Si la receta dice "agregar sal" sin decir cuánta, el cocinero se bloquea. Por eso el código debe ser **preciso**.

### Tu primer programa

```python
print("Hola, mundo")
```

`print()` es una **función** que muestra algo en pantalla. Lo que va entre comillas es un **texto** (*string*). Al ejecutarlo, verás:

```
Hola, mundo
```

### Comentarios: notas para humanos

Todo lo que viene después de `#` Python lo ignora. Sirve para explicar tu código.

```python
# Esto es un comentario, Python no lo ejecuta
print("Esto sí se ejecuta")
```

### Variables: cajas con etiqueta

Una **variable** es un nombre que guarda un valor para usarlo después. Piénsala como una caja con una etiqueta.

```python
nombre = "Ana"
edad = 25
print(nombre)
print(edad)
```

El símbolo `=` aquí **no significa "es igual a"**. Significa **"guarda este valor en esta variable"**. Esta confusión es muy común al empezar, y la vamos a retomar en la Parte 2.

Reglas para nombrar variables:

- Pueden tener letras, números y guion bajo (`_`), pero **no pueden empezar con número**.
- Distinguen mayúsculas de minúsculas: `edad` y `Edad` son variables distintas.
- Usa nombres descriptivos: `precio_total` es mejor que `x`.
- La convención en Python es `snake_case` (palabras en minúscula separadas por guion bajo).

### Tipos de datos básicos

Cada valor en Python tiene un **tipo**. Los cuatro que más vas a usar al principio:

| Tipo | Nombre en Python | Ejemplo | Para qué sirve |
|------|------------------|---------|----------------|
| Texto | `str` | `"Hola"` | Nombres, mensajes, emails |
| Entero | `int` | `42` | Edades, cantidades |
| Decimal | `float` | `19.99` | Precios, promedios |
| Verdadero/Falso | `bool` | `True`, `False` | Respuestas de sí o no |

Con `type()` puedes preguntarle a Python qué tipo es un valor:

```python
print(type("Hola"))   # <class 'str'>
print(type(42))       # <class 'int'>
print(type(19.99))    # <class 'float'>
print(type(True))     # <class 'bool'>
```

> **Ojo:** `"5"` (texto) y `5` (número) **no son lo mismo**. `"5" + "5"` da `"55"`, mientras que `5 + 5` da `10`.

### Operadores aritméticos

```python
a = 10
b = 3

print(a + b)    # 13  suma
print(a - b)    # 7   resta
print(a * b)    # 30  multiplicación
print(a / b)    # 3.333...  división
print(a // b)   # 3   división entera
print(a % b)    # 1   resto (módulo)
print(a ** b)   # 1000  potencia
```

El **módulo** (`%`) parece raro, pero en backend es muy útil. Por ejemplo, `numero % 2 == 0` te dice si un número es par.

### Pedir datos al usuario con `input()`

```python
nombre = input("¿Cómo te llamas? ")
print("Hola, " + nombre)
```

**Trampa clásica:** `input()` **siempre devuelve texto**, aunque el usuario escriba un número. Si necesitas operar con él, hay que convertirlo:

```python
edad_texto = input("¿Cuántos años tienes? ")
edad = int(edad_texto)      # convertimos texto a entero
print("El año que viene tendrás", edad + 1)
```

Funciones de conversión: `int()`, `float()`, `str()`.

### Mini ejemplo integrador

```python
nombre = input("Nombre del producto: ")
precio = float(input("Precio: "))
cantidad = int(input("Cantidad: "))

total = precio * cantidad
print("Total a pagar por", nombre, ":", total)
```

Con lo que ya sabes, este programa pide datos, los convierte al tipo correcto, calcula y muestra un resultado. Es la estructura de casi cualquier lógica de backend: **entrada → proceso → salida**.

---

## Parte 2: Condiciones lógicas en Python

Hasta ahora nuestro programa hace siempre lo mismo, sin importar los datos. Pero un backend real **decide**. Para eso existen las condiciones.

### Booleanos: la base de toda decisión

Un valor booleano solo puede ser `True` (verdadero) o `False` (falso). Se escriben con mayúscula inicial.

```python
es_mayor = True
tiene_cuenta = False
```

Casi nunca los escribimos a mano: normalmente **salen de una comparación**.

### Operadores de comparación

Comparan dos valores y devuelven `True` o `False`.

| Operador | Significa | Ejemplo | Resultado |
|----------|-----------|---------|-----------|
| `==` | igual a | `5 == 5` | `True` |
| `!=` | distinto de | `5 != 3` | `True` |
| `>` | mayor que | `3 > 5` | `False` |
| `<` | menor que | `3 < 5` | `True` |
| `>=` | mayor o igual | `5 >= 5` | `True` |
| `<=` | menor o igual | `4 <= 3` | `False` |

```python
edad = 20
print(edad >= 18)   # True
```

#### El error número uno: `=` vs `==`

- `=` **guarda** un valor: `edad = 18`
- `==` **compara** dos valores: `edad == 18`

Si confundes uno con otro, Python te dará un error o un comportamiento inesperado. Cuando leas en voz alta, di "`=` guarda" y "`==` pregunta si es igual".

### `if`: ejecutar código solo si se cumple algo

```python
edad = 20

if edad >= 18:
    print("Puedes entrar")
```

Fíjate en dos cosas:

1. La línea del `if` termina con **dos puntos** (`:`).
2. La línea siguiente está **indentada** (con 4 espacios). En Python, **la indentación no es decoración: es la sintaxis**. Todo lo que está indentado debajo del `if` pertenece a él y solo se ejecuta si la condición es verdadera.

### `else`: el plan B

```python
edad = 15

if edad >= 18:
    print("Puedes entrar")
else:
    print("Acceso denegado")
```

`else` se ejecuta cuando la condición del `if` **no** se cumple.

### `elif`: más de dos caminos

Cuando hay varias opciones, usamos `elif` (contracción de *else if*). Python revisa las condiciones **de arriba hacia abajo** y ejecuta solo la primera que sea verdadera.

```python
nota = 7

if nota >= 9:
    print("Excelente")
elif nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")
```

> **Por qué importa el orden:** si pusieras `nota >= 6` primero, un 10 caería ahí y nunca llegaría a decir "Excelente". Ordena de lo más específico a lo más general.

### Operadores lógicos: combinar condiciones

A veces una sola condición no alcanza.

| Operador | Significado | Se cumple cuando... |
|----------|-------------|---------------------|
| `and` | y | **ambas** condiciones son verdaderas |
| `or` | o | **al menos una** es verdadera |
| `not` | no | invierte el resultado |

```python
edad = 20
tiene_entrada = True

if edad >= 18 and tiene_entrada:
    print("Pasa")

dia = "sábado"
if dia == "sábado" or dia == "domingo":
    print("Es fin de semana")

esta_bloqueado = False
if not esta_bloqueado:
    print("Cuenta activa")
```

**Tabla de verdad de `and` y `or`:**

| A | B | A `and` B | A `or` B |
|---|---|-----------|----------|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

### Preguntar si algo está dentro de una colección: `in`

```python
roles_permitidos = ["admin", "editor"]
rol = "editor"

if rol in roles_permitidos:
    print("Puede modificar contenido")
```

Es mucho más limpio que escribir `rol == "admin" or rol == "editor"`, y escala bien cuando la lista crece.

### Condiciones anidadas

Puedes poner un `if` dentro de otro:

```python
usuario = "ana"
password = "1234"

if usuario == "ana":
    if password == "1234":
        print("Bienvenida")
    else:
        print("Contraseña incorrecta")
else:
    print("Usuario no existe")
```

Funciona, pero si anidas demasiado se vuelve difícil de leer. A menudo se puede simplificar con `and`:

```python
if usuario == "ana" and password == "1234":
    print("Bienvenida")
else:
    print("Credenciales inválidas")
```

(De paso, esta segunda versión es mejor en seguridad real: no le revela al atacante si el usuario existe o no.)

### Valores "truthy" y "falsy"

Python también puede evaluar valores que no son booleanos como si lo fueran. Se consideran **falsos**: `False`, `0`, `""` (texto vacío), `[]` (lista vacía) y `None`. Casi todo lo demás es verdadero.

```python
nombre = ""

if nombre:
    print("Hola,", nombre)
else:
    print("No ingresaste tu nombre")
```

Es un atajo muy usado en backend para verificar que un campo no llegó vacío.

---

## Caso integrador: validar un registro de usuario

Juntemos todo en un ejemplo cercano a lo que hace un backend real:

```python
nombre = input("Nombre: ")
edad_texto = input("Edad: ")
email = input("Email: ")

edad = int(edad_texto)

if not nombre:
    print("Error: el nombre es obligatorio")
elif edad < 18:
    print("Error: debes ser mayor de edad")
elif "@" not in email:
    print("Error: el email no es válido")
else:
    print("Registro exitoso. Bienvenido,", nombre)
```

Aquí usamos variables, `input()`, conversión de tipos, comparaciones, `not`, `in` y una cadena `if / elif / else`. Cada rama responde una pregunta distinta, y **solo una** se ejecuta.

---

## Errores comunes (y cómo leerlos)

| Error | Causa típica | Cómo arreglarlo |
|-------|--------------|-----------------|
| `SyntaxError: expected ':'` | Olvidaste los dos puntos después de `if`, `elif` o `else` | Agrégalos al final de la línea |
| `IndentationError` | Indentación inconsistente o ausente | Usa siempre 4 espacios dentro del bloque |
| `TypeError: '>=' not supported between 'str' and 'int'` | Comparaste texto con número (típico con `input()`) | Convierte con `int()` o `float()` |
| `NameError: name 'x' is not defined` | Usaste una variable antes de crearla o mal escrita | Revisa el nombre y el orden |
| La condición "no funciona" | Usaste `=` en vez de `==` | Usa `==` para comparar |

**Tip pedagógico:** los mensajes de error no son un castigo, son una pista. Lee la **última línea** del error primero: ahí Python te dice qué pasó y en qué línea.

---

## Ejercicios para practicar

1. **Saludo personalizado:** pide el nombre y la edad, y muestra "Hola, X. El año que viene tendrás Y años".
2. **Par o impar:** pide un número y di si es par o impar (pista: operador `%`).
3. **Calculadora de descuento:** pide un precio. Si es mayor a 100, aplica 10% de descuento; si no, muestra el precio normal.
4. **Clasificador de notas:** pide una nota del 0 al 10 y muestra "Excelente", "Aprobado" o "Desaprobado" según el rango.
5. **Control de acceso:** pide un rol y verifica con `in` si está en `["admin", "editor", "moderador"]`.
6. **Desafío:** pide usuario y contraseña, y muestra "Acceso concedido" solo si ambos coinciden con los que definiste en el código.

---

## Resumen

- Un **backend** recibe pedidos, procesa datos y toma decisiones.
- Las **variables** guardan valores; cada valor tiene un **tipo** (`str`, `int`, `float`, `bool`).
- `input()` siempre devuelve texto: conviértelo cuando lo necesites.
- Las **comparaciones** (`==`, `!=`, `>`, `<`, `>=`, `<=`) devuelven `True` o `False`.
- `if / elif / else` permite elegir qué código ejecutar; **la indentación define los bloques**.
- `and`, `or` y `not` combinan condiciones; `in` verifica pertenencia.
- Recuerda: `=` guarda, `==` compara.

En la siguiente etapa del módulo vas a usar estas bases para construir lógica más completa de backend. Dominar las decisiones con `if` es el paso que separa un programa que solo "repite" de uno que realmente **razona**.