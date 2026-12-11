# Definiendo la arquitectura del backend

Hasta ahora has escrito Python que corre en tu terminal. En este módulo darás un salto de nivel: pensarás como alguien que diseña un backend, no solo como alguien que escribe código. Al terminar podrás:

- Reconocer las arquitecturas backend más comunes y elegir una con criterio.
- Organizar un proyecto Python separando responsabilidades.
- Levantar tu primera API con FastAPI.
- Aislar tu proyecto en un entorno virtual para que nada se rompa entre proyectos.

> Una idea guía para todo el módulo: un buen backend no es el que tiene más código, sino el que tiene cada cosa en su lugar.

## Arquitecturas backend comunes

Un backend recibe solicitudes (requests), las procesa (lógica) y guarda o consulta información (datos). La arquitectura es la decisión de cómo se organizan esas tareas.

### Las tres arquitecturas que encontrarás siempre

**1. Monolito:** Todo el backend vive en una sola aplicación y se despliega como una unidad.

**Ventajas:**

- Es simple de desarrollar, probar y desplegar.
- Es ideal para empezar.

**Desventajas:**

- Si crece sin orden, se vuelve difícil de modificar.
- Existe el miedo a mover algo y romper todo.

**Cuándo elegirlo:** Proyectos nuevos, equipos pequeños o MVP. Es la opción correcta la mayoría de las veces. Así se ve en carpetas: un solo proyecto, un solo despliegue, con todo adentro y sin orden interno todavía.

```text
monolito/
├── main.py            # arranca la app
├── app.py             # rutas, reglas y consultas mezcladas
├── database.py
└── requirements.txt
```

**2. Arquitectura en capas (layered):** No es una alternativa al monolito: es una forma de ordenar su interior. Divide el código por tipo de responsabilidad:

| Capa | Pregunta que responde | Ejemplo |
|---|---|---|
| Presentación / API | ¿Cómo entra y sale la información? | Rutas y validación de entrada |
| Lógica de negocio (servicios) | ¿Qué reglas aplican? | «Un usuario no puede tener dos cuentas con el mismo correo electrónico» |
| Acceso a datos (repositorios) | ¿Cómo guardo y leo? | Consultas a la base de datos |

**Regla de oro:** cada capa solo habla con la que tiene debajo. La API llama a servicios; los servicios llaman a repositorios. Nunca al revés ni saltándose pasos. Así se ve en carpetas: sigue siendo un solo proyecto, pero cada carpeta representa una capa.

```text
monolito_en_capas/
├── main.py
├── routes/            # capa de presentación / API
│   └── users.py
├── services/          # capa de lógica de negocio
│   └── user_service.py
├── models/
│   └── user.py
└── requirements.txt
```

La dirección de las llamadas es siempre de arriba hacia abajo:

```text
routes → services → models
```

**3. Microservicios:** El sistema se divide en servicios pequeños e independientes, como usuarios, pagos o notificaciones. Cada uno tiene su propio código y despliegue y se comunican por red.

**Ventajas:**

- Permiten escalar y desplegar componentes por separado.
- Facilitan equipos independientes.

**Desventajas:**

- Añaden mucha complejidad: red, fallos parciales, monitoreo y datos distribuidos.
- Cuando el monolito ya duele de verdad, pero no antes.

Así se ve en carpetas: varios proyectos independientes, cada uno con su propio código, dependencias y despliegue.

```text
plataforma/
├── users-service/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── repositories/
│   ├── .venv/
│   └── requirements.txt
├── payments-service/
│   ├── main.py
│   ├── ...
│   └── requirements.txt
└── notifications-service/
    ├── main.py
    ├── ...
    └── requirements.txt
```

Cada servicio repite internamente la estructura en capas. Los servicios se comunican por red, por ejemplo con solicitudes HTTP, y no importan código de otros servicios.

### Cómo elegir, sin caer en modas

Un error clásico de principiantes es querer microservicios desde el primer día porque «es lo que usan las empresas grandes». Las empresas grandes llegaron ahí después de crecer. El camino sensato es:

```text
1. Comenzar con un monolito bien organizado
   Una aplicación, responsabilidades separadas.

              ↓

2. Separar el código por dominios
   Identificar funcionalidades y establecer límites claros.
   Ejemplo: usuarios, pagos y productos.

              ↓

3. Evaluar si realmente necesitamos microservicios
   ¿Necesitamos escalar o desplegar funcionalidades
   de manera independiente?

              ↓

4. Extraer servicios cuando exista una razón concreta
   Separar únicamente los dominios que se beneficien
   de funcionar de manera independiente.
```


## Separación por dominios y responsabilidades en Python

Todos comenzamos con un `main.py` de 600 líneas donde conviven rutas, reglas, consultas y configuración. Funciona, hasta que necesitas cambiar algo. Entonces descubres que modificar una función rompe tres cosas que no tienen relación aparente.

### Dos ejes para ordenar

Existen dos formas complementarias de separar código y conviene comprender ambas:

- **Por responsabilidad técnica:** agrupar según qué hace el código: rutas, servicios, repositorios o modelos.
- **Por dominio de negocio:** agrupar según de qué trata el código: usuarios, productos o pedidos.

En proyectos pequeños se usa la separación por responsabilidad. Cuando crecen, se combina con dominios.

### Estructura por responsabilidad

```text
mi_proyecto/
├── main.py
├── routes/
│   └── users.py
├── services/
│   └── user_service.py
└── models/
    └── user.py
```

### Estructura por dominio

```text
mi_proyecto/
├── main.py
├── users/
│   ├── routes.py
│   ├── service.py
│   ├── repository.py
│   └── models.py
└── products/
    ├── routes.py
    ├── service.py
    ├── repository.py
    └── models.py
```

La ventaja del segundo enfoque es que todo lo relacionado con «usuarios» está junto. Si mañana ese dominio se convierte en un microservicio, ya estarás casi listo para moverlo.

### Errores frecuentes

- **Sobreingeniería:** crear 15 carpetas para una aplicación de 3 endpoints. Separa cuando duela, no antes.
- **Capas que se saltan pasos:** una ruta que consulta la base de datos directamente.
- **Imports circulares:** `users` importa `products` y `products` importa `users`. Suele ser una señal de que dos dominios están mal delimitados.


## Gestión de entornos virtuales en Python

### El problema invisible

Imagina que tu proyecto A necesita la versión 1 de una biblioteca y tu proyecto B necesita la versión 2. Si instalas todo globalmente en tu computadora, solo puede quedar una. Resultado: algo se rompe y el error aparece justo cuando no lo esperas.

Un entorno virtual es una carpeta aislada con su propio Python y sus propias bibliotecas. Cada proyecto vive en su propia burbuja.

### El ciclo básico

```bash
# 1. Crear el entorno dentro de la carpeta del proyecto
python -m venv .venv

# 2. Activarlo
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install fastapi

# 4. Guardar la lista de dependencias
pip freeze > requirements.txt

# 5. Desactivarlo cuando termines
deactivate
```

Sabes que está activo porque tu terminal muestra `(.venv)` al comienzo de la línea.

### Reproducir el entorno en otra máquina

El archivo `requirements.txt` es la receta. Quien clone tu proyecto puede ejecutar:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Así obtendrá exactamente las mismas bibliotecas. Esto evita el clásico «en mi máquina funciona».

### Qué subir a Git y qué no

- **Sí:** `requirements.txt`.
- **No:** la carpeta `.venv/`. Es pesada, depende de tu sistema y se puede regenerar.

Agrega `.venv/`, `__pycache__/` y `.env` a tu `.gitignore`:

```gitignore
.venv/
__pycache__/
.env
```

Incluye también `.env`, donde van las claves de API y los secretos. Nunca subas claves a un repositorio.

### Errores comunes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `ModuleNotFoundError` aunque instalaste el paquete | El entorno no está activo | Actívalo y reinstala |
| `pip` instala en el Python equivocado | Entorno global activo | Usa `python -m pip install ...` |
| Funciona en tu máquina, no en otra | Falta un `requirements.txt` actualizado | Vuelve a ejecutar `pip freeze` |


## Introducción a FastAPI

### ¿Qué es y por qué FastAPI?

FastAPI es un framework de Python para construir APIs web. Se volvió muy popular, especialmente en proyectos de IA, por tres razones:

- Es simple: una API funcional cabe en pocas líneas.
- Valida datos automáticamente usando las anotaciones de tipos de Python.
- Genera documentación interactiva sin que escribas nada adicional.

### Tu primera API

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hola, backend"}
```

Cuando alguien hace un `GET` a la ruta `/`, FastAPI ejecuta la función y devuelve el diccionario convertido a JSON. Reconoce lo que ya sabes: un diccionario de Python es, casi literalmente, un JSON.

### Rutas con parámetros

```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

Observa `user_id: int`. Ese tipo no es decorativo: si alguien solicita `/users/abc`, FastAPI responde con un error claro de validación sin que escribas un solo `if`.

### Recibir datos con Pydantic

Pydantic nos permite definir qué datos esperamos recibir y comprobar automáticamente que esos datos cumplan las condiciones que establecimos. Por ejemplo, los datos que llegan en el cuerpo de una solicitud `POST`, defines un modelo:

```python
from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str

@app.post("/users")
def create_user(user: UserCreate):
    return {"name": user.name, "email": user.email}
```

Si falta el correo electrónico o llega un número donde va un texto, FastAPI rechaza la solicitud con un mensaje descriptivo. El modelo es tu contrato con quien consume la API.

### Los verbos HTTP

| Verbo | Para qué se usa | Ejemplo |
|---|---|---|
| `GET` | Leer | `GET /users/3` |
| `POST` | Crear | `POST /users` |
| `PUT` | Reemplazar por completo | `PUT /users/3` |
| `PATCH` | Modificar parcialmente | `PATCH /users/3` |
| `DELETE` | Eliminar | `DELETE /users/3` |

### Correrla y explorarla

Con el entorno listo, que veremos en la Parte 4, instala y levanta el servidor:

```bash
pip install "fastapi[standard]"
fastapi dev main.py
```

Abre [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). Verás una documentación interactiva desde donde podrás probar tus endpoints en el navegador. Es la mejor herramienta de aprendizaje: ejecuta, observa la respuesta, cambia el código y vuelve a ejecutar.

### Conectando con la Parte 2

FastAPI tiene el concepto de routers para dividir las rutas por dominio:

```python
# users/routes.py
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
def list_users():
    return []
```

```python
# main.py
from fastapi import FastAPI
from users.routes import router as users_router

app = FastAPI()
app.include_router(users_router)
```

Así, tu `main.py` queda diminuto y cada dominio aporta sus propias rutas. La arquitectura de la Parte 1 y la separación de la Parte 2 se materializan aquí.


## Glosario rápido

- **Arquitectura:** forma en que se organizan las piezas de un sistema.
- **Monolito:** aplicación única que se despliega completa.
- **Microservicio:** servicio pequeño e independiente dentro de un sistema mayor.
- **Capa:** grupo de código con una responsabilidad común.
- **Dominio:** área temática del negocio, como usuarios, pedidos o pagos.
- **API:** interfaz por la que un programa solicita cosas a otro.
- **Endpoint:** ruta concreta de una API, por ejemplo `GET /users`.
- **Pydantic:** biblioteca que valida datos según modelos con tipos.
- **Entorno virtual:** copia aislada de Python y sus bibliotecas para un proyecto.
- **requirements.txt:** lista de dependencias necesaria para reproducir el entorno.