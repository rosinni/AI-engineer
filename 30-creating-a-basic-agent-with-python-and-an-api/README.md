# Crear un agente básico con Python y una API

La IA puede escribir el código de un agente por ti. Lo que no puede hacer es decidir qué debe hacer, qué herramientas puede tocar y cuándo debe detenerse. Para pedírselo con precisión necesitas conocer las piezas.


## Introducción a los Agentes de IA

Pregúntale a un modelo de lenguaje (LLM): *"¿Cuánto cuesta enviar mi pedido A-102?"*

El modelo no conoce tu pedido. No tiene acceso a tu base de datos. Puede responder "no lo sé" o, peor, **inventar** un número convincente. Un LLM por sí solo es como una persona muy culta encerrada en una habitación sin teléfono: razona y redacta, pero no puede consultar nada. Un **agente** es esa misma persona con un teléfono y una lista de contactos.

```text
ANTES (solo LLM)
Tú ──► LLM ──► "Creo que cuesta unos 10 dólares"   (inventado)

DESPUÉS (agente)
Tú ──► LLM ──► pide: consultar_pedido("A-102")
                 │
        Tu código ejecuta la función
                 │
       LLM ◄── {"envio_usd": 7.5}
        │
        └──► "El envío del pedido A-102 cuesta 7,50 USD"
```

### Qué es un agente

> **Agente = LLM + instrucciones + herramientas + memoria + un ciclo**

| Pieza | Qué es | Analogía |
|---|---|---|
| **LLM** | El modelo que interpreta y decide | El cerebro |
| **Instrucciones** | El *system prompt*: rol y reglas | El manual del puesto |
| **Herramientas** | Funciones de tu código que el modelo puede pedir | Las manos |
| **Memoria** | La lista de mensajes de la conversación | La libreta de notas |
| **Ciclo** | Repetir hasta tener la respuesta | La jornada de trabajo |

La idea más importante del módulo: **el modelo no ejecuta nada**. Solo devuelve un texto estructurado que dice "quiero usar esta función con estos datos". Quien la ejecuta es tu programa, y por eso tú controlas lo que puede pasar.

### Chatbot, flujo o agente

| | Chatbot | Flujo automatizado | Agente |
|---|---|---|---|
| ¿Quién decide los pasos? | No hay pasos, solo responde | Tú, de antemano | El modelo, en cada vuelta |
| ¿Usa herramientas? | No | Sí, en orden fijo | Sí, las que necesite |
| Ejemplo | Explicar qué es una API | Al llegar un formulario, enviar un correo | "Revisa mi pedido y calcula el total" |
| Previsibilidad | Media | Alta | Menor |

**Regla práctica:** si puedes dibujar todos los pasos antes de empezar, usa un flujo. Es más barato y más fácil de depurar. Usa un agente cuando el camino depende de lo que pida la persona.

### El ciclo del agente

```mermaid
flowchart TD
    A([Mensaje del usuario]) --> B[Enviar historial y herramientas al LLM]
    B --> C{¿Pide una herramienta?}
    C -- Sí --> D[Tu código ejecuta la función]
    D --> E[Agregar el resultado al historial]
    E --> B
    C -- No --> F([Respuesta final])
```

Se resume en **pensar → actuar → observar → repetir**.

### Dos formas de crear un agente: archivos `.md` o código Python

Hasta ahora quizá hayas creado agentes **escribiendo archivos `.md`**: instrucciones como `AGENTS.md`, `copilot-instructions.md`, skills o el archivo de configuración de un asistente como OpenClaw. Eso **también es crear un agente**, y en muchos casos es la mejor opción. Entonces, ¿por qué en este módulo lo hacemos con Python y una API?

**La diferencia es quién tiene el ciclo del agente.**

```text
AGENTE CON ARCHIVOS .md
  Tú escribes ► instrucciones.md
  Una aplicación ya hecha (Copilot, Claude Code, OpenClaw...) las lee
  y ELLA ya trae el ciclo, las herramientas y la memoria.
  Tú configuras. No programas el agente.

AGENTE CON PYTHON + API
  Tú escribes ► el ciclo, las herramientas y la memoria (agente.py)
  Tu código llama al modelo a través de la API.
  Tú construyes el agente. Eres el dueño del producto.
```

Analogía: con `.md` le das un manual a una persona **ya contratada y con su oficina equipada** (otra empresa la equipó). Con Python **construyes la oficina**: decides qué escritorios, llaves y permisos existen.

| | Agente con `.md` | Agente con Python + API |
|---|---|---|
| ¿Quién ejecuta el ciclo? | La aplicación | Tu código |
| ¿Qué herramientas tiene? | Las que la aplicación ofrece | Las que tú programes (tu base de datos, tu negocio) |
| ¿Dónde vive? | Dentro de esa aplicación, con una persona escribiendo | En tu producto: web, WhatsApp, API, tarea programada |
| ¿Quién lo usa? | Tú o tu equipo | Tus usuarios, sin saber qué hay detrás |
| ¿Cómo se garantizan las reglas? | Se **piden** con texto; el modelo puede no cumplirlas | Se **imponen** con código (`MAX_PASOS`, confirmaciones) |
| Esfuerzo inicial | Bajo (escribir texto) | Mayor (programar) |

**¿Por qué Python y no solo `.md`?**

1. **Integrarlo en tu producto.** Un agente de `.md` necesita que alguien abra esa aplicación y escriba. Si quieres que atienda a tus clientes dentro de tu tienda, necesitas código que llame al modelo.
2. **Herramientas propias.** Consultar *tu* base de datos o cancelar *tus* pedidos requiere funciones que tú escribes. Las aplicaciones cerradas solo traen las suyas.
3. **Reglas que se cumplen siempre.** En un `.md` escribes "nunca canceles sin confirmar", y el modelo normalmente obedece, pero no está garantizado. En Python, la confirmación es una línea de código que no se puede saltar.
4. **Control de costos y errores.** Tú decides cuántos pasos, qué se registra y qué pasa si algo falla.
5. **Entender lo que hay debajo.** Aunque después uses herramientas con `.md`, saber que existe un ciclo, herramientas y mensajes te permite pedir y depurar mejor.

**¿Y si el `.md` alcanza?** Entonces úsalo. Es una opción válida y más rápida:

| Situación | Recomendación |
|---|---|
| Un asistente para tu propio trabajo o tu equipo | `.md` |
| Un prototipo para validar una idea | `.md` |
| Enseñar a una herramienta de código las reglas de tu proyecto | `.md` |
| Un agente que atienda a usuarios dentro de tu aplicación | Python + API |
| Herramientas conectadas a tus datos con reglas estrictas | Python + API |
| Un agente que corre solo (por ejemplo, cada noche) | Python + API |

Ambos enfoques se **combinan**: puedes usar archivos `.md` para guiar a la IA que te ayuda a escribir el agente en Python.


## Construyendo un Agente de IA Básico en Python

En la sección anterior vimos que un agente con `.md` es configurado, mientras que uno en Python es construido. Aquí construimos el ciclo nosotros mismos porque este asistente va a vivir dentro de una tienda, usar sus propios datos y tener reglas que el código garantice.

Vamos a construir un asistente de tienda que puede **consultar pedidos** y **sumar montos**. Usaremos la API de [Groq](https://console.groq.com) con el modelo `openai/gpt-oss-120b`.

> Los modelos disponibles cambian con frecuencia. Si recibes un error de modelo no encontrado, revisa la lista vigente en la documentación de Groq. Por eso el nombre del modelo va en una sola constante.

### Preparar el entorno

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install groq python-dotenv
```

Crea un archivo `.env` con tu clave:

```text
GROQ_API_KEY=tu_clave_aqui
```

Y un `.gitignore` para no publicarla:

```text
.env
.venv/
```

### Primera llamada a la API

```python
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()  # lee GROQ_API_KEY del entorno

respuesta = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "Respondes en español y en una frase."},
        {"role": "user", "content": "¿Qué es una API?"},
    ],
)
print(respuesta.choices[0].message.content)
```

Los **roles** indican quién habla:

| Rol | Quién es |
|---|---|
| `system` | Las reglas del agente |
| `user` | La persona |
| `assistant` | El modelo |
| `tool` | El resultado de una función |

La API **no recuerda** llamadas anteriores. La "memoria" es la lista `messages` que envías completa cada vez.

### Radiografía de una herramienta

Cada herramienta tiene dos partes: la **función real** y su **descripción** para el modelo.

```python
# (A) Lo que se EJECUTA. El modelo no ve este código.
def consultar_pedido(pedido_id):
    ...

# (B) Lo que el modelo LEE.
{
    "type": "function",
    "function": {
        "name": "consultar_pedido",          # ① debe coincidir con la función
        "description": "Devuelve estado y montos de un pedido.",  # ② cuándo usarla
        "parameters": {                      # ③ qué datos necesita
            "type": "object",
            "properties": {"pedido_id": {"type": "string"}},
            "required": ["pedido_id"],       # ④ obligatorios
        },
    },
}
```

Compara estas descripciones:

- ❌ `"Busca cosas"`: el modelo no sabe cuándo usarla.
- ✅ `"Devuelve estado y montos de un pedido a partir de su ID, por ejemplo A-102."`

### El agente completo

Guarda esto como `agente.py`:

```python
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()
MODELO = "openai/gpt-oss-120b"
MAX_PASOS = 5

PEDIDOS = {
    "A-102": {"estado": "en camino", "producto_usd": 40.0, "envio_usd": 7.5},
    "B-205": {"estado": "entregado", "producto_usd": 15.0, "envio_usd": 3.0},
}


# ---------- 1. Funciones reales ----------
def consultar_pedido(pedido_id):
    return PEDIDOS.get(pedido_id.upper(), {"error": "Pedido no encontrado"})


def sumar(montos):
    return {"total": round(sum(montos), 2)}


FUNCIONES = {"consultar_pedido": consultar_pedido, "sumar": sumar}


# ---------- 2. Descripciones para el modelo ----------
def herramienta(nombre, descripcion, propiedades):
    return {
        "type": "function",
        "function": {
            "name": nombre,
            "description": descripcion,
            "parameters": {
                "type": "object",
                "properties": propiedades,
                "required": list(propiedades),
            },
        },
    }


HERRAMIENTAS = [
    herramienta(
        "consultar_pedido",
        "Devuelve estado y montos en USD de un pedido, por ejemplo A-102.",
        {"pedido_id": {"type": "string"}},
    ),
    herramienta(
        "sumar",
        "Suma una lista de montos. Úsala para calcular totales.",
        {"montos": {"type": "array", "items": {"type": "number"}}},
    ),
]


# ---------- 3. Ejecutar de forma segura ----------
def ejecutar(nombre, argumentos_json):
    try:
        argumentos = json.loads(argumentos_json)
        return FUNCIONES[nombre](**argumentos)
    except Exception as error:
        # El error vuelve al modelo para que pueda corregirse
        return {"error": str(error)}


# ---------- 4. El ciclo ----------
def agente(mensajes):
    for paso in range(MAX_PASOS):
        respuesta = client.chat.completions.create(
            model=MODELO, messages=mensajes, tools=HERRAMIENTAS
        )
        mensaje = respuesta.choices[0].message

        # Sin herramientas: es la respuesta final
        if not mensaje.tool_calls:
            mensajes.append({"role": "assistant", "content": mensaje.content})
            return mensaje.content

        # Guardar lo que pidió el modelo
        mensajes.append({
            "role": "assistant",
            "tool_calls": [t.model_dump() for t in mensaje.tool_calls],
        })

        # Ejecutar cada herramienta y devolver el resultado
        for llamada in mensaje.tool_calls:
            nombre = llamada.function.name
            resultado = ejecutar(nombre, llamada.function.arguments)
            print(f"  🔧 {nombre}({llamada.function.arguments}) → {resultado}")
            mensajes.append({
                "role": "tool",
                "tool_call_id": llamada.id,
                "content": json.dumps(resultado, ensure_ascii=False),
            })

    return "No pude terminar la tarea dentro del límite de pasos."


# ---------- 5. Conversación ----------
def main():
    mensajes = [{
        "role": "system",
        "content": (
            "Eres el asistente de una tienda. Respondes en español. "
            "Usa las herramientas para obtener datos y nunca los inventes."
        ),
    }]
    while True:
        texto = input("\nTú: ")
        if texto.lower() == "salir":
            break
        mensajes.append({"role": "user", "content": texto})
        print("Agente:", agente(mensajes))


if __name__ == "__main__":
    main()
```

### Qué pasa por dentro

Escribe: `¿Cuál es el total del pedido A-102?` Verás algo parecido a esto (la redacción y el orden pueden variar):

```text
  🔧 consultar_pedido({"pedido_id":"A-102"}) → {'estado': 'en camino', ...}
  🔧 sumar({"montos":[40.0,7.5]}) → {'total': 47.5}
Agente: El total del pedido A-102 es 47,50 USD.
```

| Vuelta | El modelo decide | Tu código hace |
|---|---|---|
| 1 | Necesito los datos del pedido | Ejecuta `consultar_pedido` |
| 2 | Ahora sumo producto y envío | Ejecuta `sumar` |
| 3 | Ya puedo responder | Devuelve el texto |

### Protecciones mínimas

| Riesgo | Protección |
|---|---|
| Ciclo infinito y gasto de tokens | `MAX_PASOS` |
| Argumentos mal formados | `try/except` en `ejecutar` |
| Funciones no autorizadas | Solo se ejecuta lo registrado en `FUNCIONES` |
| Clave expuesta | `.env` + `.gitignore` |
| Acciones irreversibles (borrar, pagar) | Pedir confirmación humana antes de ejecutar |

Nunca uses `eval()` para ejecutar texto generado por un modelo.

---

## Práctica para ti

Agrega al agente la herramienta `cancelar_pedido`. Completa los `TODO`:

```python
def cancelar_pedido(pedido_id):
    # TODO 1: si el pedido no existe, devuelve un error
    # TODO 2: si ya fue entregado, no permitas cancelarlo
    # TODO 3: pide confirmación con input() antes de cancelar
    # TODO 4: cambia el estado a "cancelado" y devuelve el resultado
    pass

# TODO 5: regístrala en FUNCIONES
# TODO 6: descríbela en HERRAMIENTAS
```

**Pruebas que debe superar:**

| Mensaje | Resultado esperado |
|---|---|
| "Cancela A-102" | Pide confirmación y cancela |
| "Cancela B-205" | Explica que ya fue entregado |
| "Cancela Z-999" | Informa que no existe |
| "¿Qué es un pedido?" | Responde sin cancelar nada |


## Cómo pedírselo a una IA

❌ **Vago:** "Hazme un agente en Python."

✅ **Explícito:**

```text
Crea un agente en Python con el SDK de Groq y tool calling.

Objetivo: atender consultas de pedidos de una tienda.
Herramientas: consultar_pedido(pedido_id) y sumar(montos).
Ciclo: máximo 5 pasos; termina cuando no haya tool_calls.
Errores: devuélvelos al modelo como JSON.
Seguridad: clave desde .env, sin eval, confirmación antes de modificar datos.
Entrega: un solo archivo, comentado, y 4 mensajes de prueba.
```

Antes de aceptar el código, revisa:

- [ ] ¿Hay un límite de pasos?
- [ ] ¿Cada resultado de herramienta lleva su `tool_call_id`?
- [ ] ¿Las descripciones dicen cuándo usar cada herramienta?
- [ ] ¿La clave está fuera del código?
- [ ] ¿Las acciones que modifican datos piden confirmación?


## Glosario y cierre

| Término | Significado |
|---|---|
| **LLM** | Modelo de lenguaje que genera texto |
| **API** | Puerta para que tu programa use un servicio |
| **Tool calling** | El modelo pide ejecutar una función |
| **System prompt** | Instrucciones base del agente |
| **Token** | Fragmento de texto que el modelo procesa y que se contabiliza |