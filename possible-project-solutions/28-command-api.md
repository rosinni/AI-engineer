# Construir un backend de voz a acción con FastAPI y Groq

El objetivo de **Voice Command API** es construir el backend de una aplicación de gestión de tareas controlada por voz sobre el repositorio `voice-command-api`.

El sistema debe permitir que el flujo funcione de extremo a extremo:

1. El usuario habla o envía una transcripción de audio.
2. El backend interpreta la intención con Groq, sin reglas manuales basadas en palabras clave.
3. Ejecuta o mapea la acción sobre un almacén de tareas en memoria.
4. Devuelve una respuesta clara para que el frontend actualice la lista sin ser modificado.

El almacenamiento no debe utilizar bases de datos ni archivos en disco.

> Para un AI Engineer principiante, este proyecto entrena una habilidad central: trabajar sobre un repositorio existente con criterio, anclando el contexto en el código, pidiendo por bloques acotados y auditando cada entrega antes de avanzar.

## Paso 1: Preparar el entorno y crear `CONTEXT.md`

Crea tu archivo `.env` a partir de `.env.example`, incluye tu `GROQ_API_KEY` y los valores de configuración necesarios.

Instala las dependencias y arranca el servidor:

```bash
uv sync
uv run uvicorn src.main:app --reload
```

Crea un archivo `CONTEXT.md` en el repositorio con una fotografía real del proyecto:

- Propósito del proyecto.
- Flujo de datos.
- Estructura de `src/app/`, incluidas las carpetas `api`, `core`, `schemas`, `services` y `utils`.
- Archivos principales: `pyproject.toml`, `uv.lock` y `.env.example`.
- Estado inicial del proyecto.
- Reglas obligatorias:
  - Almacenamiento exclusivamente en memoria.
  - Sin base de datos.
  - Sin archivos en disco.
  - Sin detección manual de intención mediante `if` o palabras clave.
  - No modificar `/frontend`.

### ¿Por qué hacerlo así?

Guardar las reglas y la estructura del proyecto solo en el chat hace que se pierdan al cambiar de sesión o abrir otra tarea. `CONTEXT.md` proporciona una fuente de verdad persistente, versionable y consultable tanto para el equipo como para las herramientas de IA.

### Prompt sugerido

```plaintext
Revisa `pyproject.toml`, `uv.lock`, `.env.example`, `src/main.py`, `src/app/main.py` y las carpetas de `src/app/` (`api`, `core`, `schemas`, `services`, `utils`), junto con las especificaciones del proyecto.

Crea un archivo `CONTEXT.md` en el repositorio que quede como contexto persistente e incluya:

1. Propósito general y flujo de datos: voz/transcripción -> Groq -> endpoints `/tasks` y orquestación.
2. Mapa real del proyecto: dependencias, variables de entorno, estructura de carpetas y qué está listo vs. pendiente.
3. Reglas obligatorias: almacenamiento en memoria sin base de datos ni archivos, sin `if`/palabras clave para detectar intenciones y `/frontend` sin modificar.
4. Estado inicial y checklist de verificación.

No escribas código de endpoints todavía; crea únicamente `CONTEXT.md` a partir de lo que existe en el repo.
```

## Paso 2: Auditar los contratos existentes

Antes de escribir código, inspecciona:

- `src/app/core/config.py`
- `src/app/schemas/voice.py`
- `src/app/utils/language.py`
- `src/app/api/routes/tasks.py`
- `src/app/api/routes/instruction.py`
- `src/app/api/routes/transcribe.py`

Identifica:

- Los nombres exactos de los modelos Pydantic.
- Los campos obligatorios y opcionales.
- Las configuraciones de `Settings`.
- Las rutas ya declaradas.

### ¿Por qué hacerlo así?

Los contratos de datos y la configuración suelen venir predefinidos en una plantilla. Leerlos primero evita inventar nombres de campos distintos, duplicar lógica o romper lo que el frontend o las pruebas ya esperan.

### Prompt sugerido

```plaintext
Lee `CONTEXT.md`, `src/app/core/config.py`, `src/app/schemas/voice.py`, `src/app/utils/language.py` y los archivos en `src/app/api/routes/` (`tasks.py`, `instruction.py`, `transcribe.py`).

No modifiques ningún archivo todavía. Devuélveme un resumen claro con:

1. Los nombres y campos exactos de los modelos Pydantic existentes.
2. Qué variables y valores tiene `Settings` en `config.py` y qué helpers existen en `utils/`.
3. Qué está pendiente en cada archivo de `routes/` y `services/` antes de empezar a codificar.
```

## Paso 3: Implementar el almacén en memoria y el CRUD de `/tasks`

Crea la lógica de almacenamiento y operaciones dentro de `src/app/services/`:

- Usa una lista en memoria a nivel de módulo.
- Genera IDs de manera auto-incremental: `1`, `2`, `3`, etc.
- Representa cada tarea como un diccionario con `id`, `title` y `done`.

Implementa en `src/app/api/routes/tasks.py`:

- `GET /tasks`
- `POST /tasks`
- `PUT /tasks/{task_id}`
- `PATCH /tasks/{task_id}`
- `DELETE /tasks/{task_id}`

Usa validación con Pydantic y códigos HTTP coherentes:

- `201`: tarea creada.
- `200`: operación exitosa.
- `404`: el ID no existe.
- `422`: datos inválidos.

### ¿Por qué hacerlo así?

Separar la lógica de memoria en `services/` y el manejo HTTP en `routes/tasks.py` mantiene el código limpio y reutilizable. Además, permite que el flujo de voz ejecute operaciones sobre las mismas tareas sin duplicar reglas ni depender de una base de datos.

### Prompt sugerido

```plaintext
Revisa `CONTEXT.md`, `src/app/schemas/voice.py` y `src/app/api/routes/tasks.py`.

Reglas:

1. No modifiques `/frontend`.
2. Usa una lista en memoria a nivel de módulo como almacén de datos, sin base de datos ni archivos en disco, con IDs auto-incrementales.
3. Aplica validación con Pydantic:
   - Limpia los espacios en los extremos de `title`.
   - Rechaza campos extra donde corresponda.
   - Implementa actualización parcial en `PATCH` mediante `model_dump(exclude_unset=True)`.
   - No pises campos omitidos.
   - No aceptes `null` donde no aplique.
4. Devuelve `404` cuando un `task_id` no exista y `201` al crear una tarea.

Implementa el servicio en `src/app/services/` y los endpoints en `src/app/api/routes/tasks.py`.

Al terminar, indica qué archivos creaste o modificaste y qué casos probar en `/docs`.
```

## Paso 4: Implementar la extracción de intención con Groq

El endpoint `POST /instruction` debe delegar toda la interpretación de la transcripción al modelo de Groq.

Crea un servicio en `src/app/services/` que:

- Reciba la transcripción.
- Reciba el estado actual de las tareas en memoria.
- Llame al modelo de Groq configurado en `Settings`.
- Utilice un system prompt estricto.
- Devuelva un `InstructionPayload` válido.

Conecta el servicio con `src/app/api/routes/instruction.py`:

- Limpia posibles marcas de formato incluidas en la respuesta del modelo.
- Valida el resultado con Pydantic.
- Maneja respuestas inválidas, comandos ambiguos y comandos no reconocidos mediante errores controlados.

### ¿Por qué hacerlo así?

Prohibir reglas manuales basadas en `if` o palabras clave obliga a diseñar un system prompt adecuado y a enviar al LLM el contexto necesario, incluida la lista actual de tareas para resolver referencias por nombre o ID sin inventar IDs inexistentes.

### Prompt sugerido

```plaintext
Revisa `CONTEXT.md`, `src/app/core/config.py`, `src/app/schemas/voice.py` y `src/app/api/routes/instruction.py`.

Reglas:

1. No modifiques `/frontend` ni uses base de datos.
2. Está prohibido usar `if`, `elif` ni palabras clave para detectar intenciones. Toda la interpretación debe delegarse a Groq.
3. Envía al LLM:
   - La transcripción.
   - La lista actual de tareas en memoria.
4. Usa un system prompt que exija responder únicamente con un JSON válido con los campos `endpoint`, `method` y `params` para `/tasks` y `/tasks/{task_id}`.
5. Limpia muletillas de voz.
6. Devuelve un indicador controlado si:
   - La tarea no existe.
   - La referencia es ambigua.
   - El comando no se reconoce.
7. Limpia posibles bloques Markdown antes de analizar el JSON.
8. Valida el resultado con `InstructionPayload`.

Crea el servicio en `src/app/services/` e implementa `POST /instruction` en `src/app/api/routes/instruction.py`.

Indica qué archivos tocaste y qué casos probar.
```

## Paso 5: Implementar el orquestador de transcripción

Implementa `GET /` y `POST /transcribe` en `src/app/api/routes/transcribe.py`, apoyándote en un servicio de `src/app/services/`.

### Endpoint `GET /`

Devuelve:

```json
{"status": "ok"}
```

### Endpoint `POST /transcribe`

Recibe datos por `multipart/form-data`:

- Un archivo de audio.
- Un parámetro opcional `language`, validado con `src/app/utils/language.py`.

El flujo debe:

1. Transcribir el audio con Groq Whisper mediante `groq_transcription_model`.
2. Extraer la instrucción con el servicio de intención.
3. Ejecutar la acción sobre el almacén en memoria.
4. Devolver `TranscribeFlowResponse` con:
   - `transcription`
   - `instruction`
   - `result`

### ¿Por qué hacerlo así?

Encadenar transcripción, extracción de intención y ejecución en una única orquestación permite comprobar el flujo completo desde el audio hasta el cambio de estado en memoria, reutilizando los servicios existentes sin duplicar lógica.

### Prompt sugerido

```plaintext
Revisa `CONTEXT.md`, `src/app/core/config.py`, `src/app/schemas/voice.py`, `src/app/utils/language.py` y `src/app/api/routes/transcribe.py`.

Reglas:

1. No modifiques `/frontend` ni uses base de datos.
2. Implementa `GET /` retornando `{"status": "ok"}`.
3. Implementa `POST /transcribe` con `multipart/form-data`.
4. Recibe el archivo de audio y el parámetro opcional `language`.
5. Valida `language` con `language.py` si se envía.
6. Transcribe con Groq Whisper mediante `groq_transcription_model`.
7. Obtén un `InstructionPayload` con el servicio de intención.
8. Ejecuta la acción sobre el almacén en memoria.
9. Devuelve `TranscribeFlowResponse`.

Crea la lógica necesaria en `src/app/services/` y completa `src/app/api/routes/transcribe.py`.

Al finalizar, indica qué archivos modificaste y cómo verificar el flujo completo.
```

## Paso 6: Auditar, probar extremo a extremo y actualizar `CONTEXT.md`

Prueba los endpoints mediante `/docs` o pruebas automatizadas:

### CRUD de `/tasks`

- `200`: respuestas exitosas.
- `201`: creación exitosa.
- `404`: tarea inexistente.
- `422`: datos inválidos.

### `POST /instruction`

Prueba:

- Creación con muletillas.
- Lectura de tareas.
- Actualización parcial y total.
- Borrado por nombre o por ID.
- Tarea inexistente.
- Referencias ambiguas.
- Ruido o texto vacío.

### `POST /transcribe`

Verifica que el flujo completo:

1. Reciba el audio.
2. Transcriba el contenido.
3. Detecte la instrucción mediante Groq.
4. Ejecute la acción.
5. Devuelva la respuesta esperada.

También revisa el código para confirmar:

- No existe lógica manual de detección de intenciones con `if` o palabras clave.
- No se modificó `/frontend`.
- El flujo funciona desde la interfaz de voz en el navegador.
- `CONTEXT.md` refleja el estado final y las decisiones técnicas relevantes.

### ¿Por qué hacerlo así?

Un AI Engineer no debe dar por terminado un proyecto solo porque el servidor arrancó. Es necesario auditar las restricciones, comprobar casos límite y dejar documentado en el repositorio el estado real del sistema para futuras iteraciones.

### Prompt sugerido

```plaintext
Revisa `CONTEXT.md` y los archivos implementados en `src/app/services/` y `src/app/api/routes/`.

Realiza una auditoría final y actualiza `CONTEXT.md`:

1. Verifica que no exista lógica manual de detección de intenciones con `if`/palabras clave ni modificaciones en `/frontend`.
2. Proporciona una lista de pruebas clave:
   - CRUD.
   - `POST /instruction` con casos válidos, ambiguos, inexistentes y vacíos.
   - `POST /transcribe`.
3. Actualiza el estado y el checklist en `CONTEXT.md` reflejando lo implementado y las decisiones técnicas tomadas.
```