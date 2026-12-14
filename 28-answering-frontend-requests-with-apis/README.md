# Responder solicitudes de frontend con APIs

Como AI Engineer, muchas veces el código lo escribirá una IA. Tu trabajo no es competir con ella escribiendo todo de memoria, sino decidir qué se construye, pedirlo con precisión y comprobar que funcione en la realidad.

Para que tu cerebro construya un mapa mental sólido y no dependa de copiar y pegar a ciegas, primero veremos cómo se ven y qué hacen las piezas, luego leeremos código real para reconocerlas y, por último, las pondremos a prueba con casos concretos.

## El modelo mental: el restaurante

Piensa en un restaurante:

- **Frontend:** es la mesa, donde el usuario ve la carta, pide y recibe su plato.
- **Backend:** es la cocina, donde se preparan y guardan las cosas.
- **API:** es el mesero con el menú. Toma la orden (_request_), la lleva a la cocina y vuelve con el resultado (_response_), casi siempre en formato JSON.

Tú diseñas el restaurante. La IA ayuda a levantar las paredes, pero si solo le dices: «hazme una cocina», ella inventará el menú, los platos y las reglas por su cuenta.

## Antes de pedir código: vago vs. explícito

Observa la diferencia entre pedir a ciegas y pedir con criterio:

### Prompt vago

> Hazme un backend para mi app de tareas.

### Prompt explícito

> Crea una API REST con FastAPI para gestionar tareas. Necesito endpoints para listar, ver, crear, actualizar parcialmente y borrar. Guarda los datos en memoria, responde 404 si la tarea no existe y habilita CORS para `http://localhost:5173`.

En el segundo prompt tú decides el framework, las operaciones, dónde viven los datos, qué pasa si algo no existe y desde qué dirección del navegador se permite el acceso. Cada cosa que no especificas, la IA la supone.

## Construyendo una API de Python para servir al frontend

Cuando el frontend habla con tu backend, envía una solicitud (_request_) y recibe una respuesta (_response_). Para pedir un buen backend con IA, estas son las piezas que debes nombrar:

| Componente | Qué es | Qué decides tú en el prompt | Ejemplo práctico |
| --- | --- | --- | --- |
| Framework | La base que estructura rutas y respuestas | Qué librería usar | FastAPI, Flask o Django REST Framework |
| Servidor | El proceso que mantiene la API escuchando | Cómo levantar la app | Uvicorn en FastAPI |
| Endpoint | Un método HTTP más una ruta | Qué acciones existen | `GET /tasks`, `POST /tasks` |
| Parámetro de ruta | Un dato dentro de la URL para identificar un recurso | Qué identificador usar | `/tasks/3` |
| Parámetro de consulta | Datos al final de la URL para filtrar u ordenar | Qué filtros o paginación ofrecer | `/tasks?done=true` |
| Cuerpo (_body_) | Los datos que envía el cliente al crear o editar | Qué campos se aceptan | `{"title": "Estudiar"}` |
| Código de estado | El número que resume el resultado de la operación | Qué devolver en éxito y error | `200`, `201`, `204`, `404`, `422` |
| CORS | Regla del navegador para permitir llamadas desde otro origen | La URL exacta del frontend | `http://localhost:5173` |
| Persistencia | Dónde se guardan los datos | Memoria, SQLite o PostgreSQL | Memoria para empezar, base de datos en producción |
| Variables de entorno | Configuración y secretos fuera del código | Qué cambia entre entornos | `DATABASE_URL`, `ALLOWED_ORIGINS` |

### El contrato: decídelo antes de pedir código

Antes de generar código, define tu tabla de endpoints:

| Método | Ruta | Qué hace | Respuesta esperada |
| --- | --- | --- | --- |
| `GET` | `/tasks` | Lista todas las tareas | `200` |
| `GET` | `/tasks/{task_id}` | Devuelve una tarea por su ID | `200` o `404` si no existe |
| `POST` | `/tasks` | Crea una tarea nueva | `201` |
| `PATCH` | `/tasks/{task_id}` | Modifica solo los campos enviados | `200` o `404` si no existe |
| `DELETE` | `/tasks/{task_id}` | Elimina una tarea | `204` o `404` si no existe |

> **Distinción clave:** no confundas `PUT` con `PATCH`. `PUT` reemplaza el recurso completo; `PATCH` actualiza solo los campos que envías.

### Aprende a leer lo que genera la IA

No necesitas memorizar cada línea de memoria, pero sí saber leerla y auditarla:

```python
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )
    return tasks[task_id]
```

- `@app.get("/tasks/{task_id}")` define el endpoint y el parámetro de ruta `task_id`, tipado como `int`.
- `HTTPException(status_code=404, ...)` corta el flujo y devuelve un `404` limpio cuando el ID no existe.

### Auditoría rápida tras recibir el código

- ¿Están todos los endpoints del contrato con sus códigos de estado (`200`, `201`, `204`, `404`)?
- Si pides un ID que no existe, ¿responde `404` en lugar de romper con un `500`?
- ¿CORS permite tu frontend en lugar de dejar abierto `*` sin criterio?
- Si usa memoria, ¿tienes claro que al reiniciar el servidor los datos desaparecen?

## Validar y serializar datos con Pydantic

Imagina una fiesta sin control en la entrada: cualquiera entra con lo que sea y rompe la música. Pydantic es el portero con la lista de reglas:

- **Validar:** comprobar que los datos que entran cumplen las reglas esperadas.
- **Serializar:** convertir objetos de Python a un formato que pueda viajar por la red, como JSON.

### El vocabulario para pedir validación con precisión

| Concepto | Para qué sirve | Cómo pedirlo en el prompt |
| --- | --- | --- |
| Modelo (`BaseModel`) | Define la forma y tipos de los datos | «Crea modelos Pydantic» |
| Modelos separados | Distingue lo que entra, lo que se edita y lo que sale | «Usa `TaskCreate`, `TaskUpdate` y `TaskResponse`» |
| Tipos | Define si un campo es texto, número, booleano, etc. | «`done` es booleano» |
| Obligatorio vs. opcional | Indica qué campo es exigido y cuál puede omitirse | «`title` es obligatorio al crear» |
| Restricciones (`Field`) | Fija mínimos, máximos o rangos | «`title` de 3 a 80 caracteres» |
| Valores cerrados (`Literal`, `Enum`) | Limita a un conjunto fijo de opciones | «`priority` solo puede ser `low`, `medium` o `high`» |
| Validadores propios | Aplica reglas de negocio específicas | «La fecha límite no puede estar en el pasado» |
| Campos extra prohibidos | Rechaza claves inesperadas en el JSON | `Configura extra="forbid"` |
| Modelo de respuesta (`response_model`) | Controla qué campos salen hacia el cliente | «No expongas campos internos ni contraseñas» |
| Actualización parcial (`exclude_unset`) | Evita sobrescribir campos que no vinieron en el PATCH | «Aplica solo los campos enviados en PATCH» |

### Mira el cambio: código sin validar vs. con Pydantic

#### Antes: diccionario suelto, sin control real

```python
@app.post("/tasks")
def create_task(payload: dict):
    tasks.append({"title": payload["title"], "done": False})
    return tasks[-1]
```

Si envían `{}`, `{"title": "   "}` o `{"title": "x", "id": 999}`, este código acepta basura o falla con errores poco claros.

#### Después: con modelos separados y reglas claras

```python
class TaskCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )
    title: str = Field(..., min_length=3, max_length=80)


class TaskUpdate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )
    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=80
    )
    done: bool | None = None
```

En el PATCH, al actualizar, solo tomas los campos realmente enviados:

```python
update_data = payload.model_dump(exclude_unset=True)
```

Ten cuidado: si `title` llega explícitamente como `null` (`None`), debe rechazarse si no está permitido.

### Prompt de práctica para Pydantic

> Agrega validación con Pydantic a mi API de tareas. Crea modelos separados para crear (`TaskCreate`), actualizar (`TaskUpdate`) y responder (`TaskResponse`). En `TaskCreate`, `title` es obligatorio, limpia espacios en los extremos y tiene entre 3 y 80 caracteres. Prohibe campos adicionales (`extra="forbid"`). En PATCH, todos los campos son opcionales de enviar, no aceptan `null` (`None`) y solo se modifican los campos presentes en la solicitud.

### Comprueba que funciona en `/docs`

Cuando algo incumple las reglas, FastAPI responde `422`, indicando en `loc` dónde está el fallo y en `msg` qué ocurrió:

| Qué envías | Resultado esperado | Por qué |
| --- | --- | --- |
| `POST /tasks` con `{}` | `422` | Falta `title`, obligatorio |
| `POST /tasks` con `{"title": "   "}` | `422` | Tras limpiar espacios, no cumple la longitud mínima |
| `POST /tasks` con `{"title": "Leer", "id": 99}` | `422` | Campo extra `id` prohibido |
| `PATCH /tasks/1` con `{"done": true}` | `200` y solo cambia `done` | Actualización parcial limpia |
| `PATCH /tasks/1` con `{"title": null}` | `422` | No se acepta `null` en `title` |

## Documentación de API: tu menú y tu contexto para la IA

Una API sin documentación es un restaurante sin menú. Además, en AI Engineering la documentación cumple un doble rol:

- Explica el sistema a otras personas.
- Sirve como contexto preciso para que la IA genere el frontend sin inventar rutas ni nombres de campos.

### Las piezas clave

- `/openapi.json` (OpenAPI): el contrato técnico legible por herramientas y generadores de código.
- `/docs` (Swagger UI): interfaz interactiva para inspeccionar y probar endpoints en el navegador.
- `/redoc` (ReDoc): vista estructurada pensada para lectura de referencia.
- `tags`: agrupa endpoints por temática, por ejemplo, `Tasks`.
- `summary` y `description`: aclaran qué hace cada endpoint y qué reglas o bordes tiene.
- `examples`: muestran payloads reales y válidos.
- `responses`: documentan respuestas de error relevantes, como `404` o `422`.
- `README.md`: explica cómo instalar dependencias, arrancar el servidor y hacer una primera prueba.

FastAPI genera la base técnica automáticamente, pero el sentido de negocio, los ejemplos realistas y los casos de error los defines tú.

### Prompt de práctica para documentar

> Documenta mi API FastAPI sin modificar su comportamiento ni sus rutas. Configura título y versión, agrupa los endpoints con tags, redacta `summary` y `description` en español claro, agrega ejemplos en los modelos Pydantic y documenta las respuestas `404` y `422`. Crea también un `README.md` con pasos de instalación, ejecución y un ejemplo completo de solicitud y respuesta.

## Trampas frecuentes de la IA al armar FastAPI

Cuando pidas velocidad a la IA, vigila estos cuatro deslices habituales:

1. **Códigos imprecisos:** devolver `200` en `POST` en lugar de `201`, o devolver cuerpo en `DELETE` en vez de `204`.
2. **Un solo modelo para todo:** reutilizar el mismo modelo de salida con campos como `id` para la entrada, permitiendo que el cliente intente imponer IDs.
3. **CORS demasiado amplio:** dejar `allow_origins=["*"]` cuando el requisito era un origen concreto como `http://localhost:5173`.
4. **Documentación desconectada del código:** descripciones que prometen campos o errores que el endpoint no implementa.

## Plantilla base para tus prompts de backend

Usa esta estructura cada vez que inicies o amplíes un backend con IA:

```plaintext
Objetivo: [qué debe permitir la API]
Tecnología: [framework, versión/herramientas y persistencia]
Endpoints: [método, ruta, propósito y código de éxito de cada uno]
Datos: [campos, tipos, obligatorios, límites y reglas de validación]
Errores: [casos de error y códigos HTTP esperados, ej. 404, 422]
Acceso: [origen permitido en CORS y reglas de autenticación si aplican]
Documentación: [qué debe explicar en OpenAPI/Swagger y en el README]
Restricciones: [qué no debe cambiar ni agregar, ej. sin base de datos o sin lógica manual]
Verificación: [casos concretos que probarás para darlo por válido]
```