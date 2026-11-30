# Habla con la Máquina: cómo resolver el proyecto paso a paso

Un chat que conversa con un modelo de lenguaje real a través de la API de Groq. Pero el chat es la excusa. Lo que de verdad practicas es **seguir el recorrido de un dato** desde que el usuario escribe hasta que queda guardado, y **dirigir a la IA** para que lo construya por ti.

Ya conoces dos herramientas que vas a usar aquí:

- **SDD (Spec-Driven Development):** primero la especificación, después el código.
- **Context engineering:** darle a la IA el contexto justo en cada momento, ni más ni menos.

Este proyecto es donde esas dos ideas se encuentran con el flujo de datos del módulo: estado, servidor y navegador, sesión, promesas y APIs.

> **La regla del proyecto:** no abras la IA hasta tener clara tu spec. Y nunca le pidas "hazlo todo". Pídele una cosa a la vez, con el contexto que esa cosa necesita.

## Antes de empezar: dos detalles del enunciado

Léelos bien porque pueden hacerte perder tiempo.

**1. El modelo.** El brief menciona `qwen/qwen3.6-27b`, pero una de las tareas habla de "Llama 3". Si las dos instrucciones no coinciden, no adivines: entra a tu consola de Groq, mira qué modelos tienes disponibles en el plan gratuito, elige uno y **anótalo en tu spec**. Los nombres de modelos cambian con frecuencia, y esa es una buena razón para que el modelo sea un valor que se configura en un solo lugar y no repetido por todo el código.

**2. La clave.** El proyecto te pide guardarla como `NEXT_PUBLIC_GROQ_API_KEY`. Ese prefijo hace que la clave viaje al navegador, y eso significa que **cualquiera que abra las herramientas del navegador puede verla**. Para este prototipo es lo que pide el ejercicio, pero hazte la pregunta de la sección 2 del módulo: *¿esto es secreto?* Si la respuesta es sí, su lugar es la cocina (el servidor). Al final del artículo verás cómo mejorarlo.


## Paso 1: Escribe la spec

**Qué haces:** antes de pedirle nada a la IA, creas un archivo `spec.md` y respondes las seis preguntas de la checklist del AI Engineer, aplicadas a este proyecto.

**Qué debe contener tu spec:**

- **Los datos de la aplicación.** Piensa en la lista de mensajes, el texto que el usuario está escribiendo, si estamos esperando una respuesta, si hubo un error, los tokens acumulados y las métricas de la última respuesta.
- **De dónde viene cada dato.** Los mensajes los produce el usuario y la IA. Los tokens y las métricas vienen de la respuesta de la API.
- **Dónde se ejecuta cada cosa.** En este proyecto, la llamada a la API sale desde el navegador.
- **Qué ve el usuario en cada estado.** Cargando, con datos y con error. Escríbelos los tres.
- **Qué debe sobrevivir a una recarga.** La conversación sí. ¿Y los tokens acumulados? Decide tú, pero decídelo ahora.
- **Criterios de aceptación.** Copia los criterios de evaluación del README como lista de comprobación.

**Cómo verificar que está bien:** alguien que no conozca el proyecto debería poder leer tu spec y entender qué se construye sin hacerte preguntas.

**Por qué importa:** esta spec es el contexto que le vas a dar a la IA en todos los pasos siguientes. Si es vaga, todo lo que salga de ahí será vago.


## Paso 2: Dibuja el viaje del dato

**Qué haces:** con Excalidraw (ya lo conoces) dibujas el recorrido completo de un mensaje:

1. El usuario escribe y envía.
2. El mensaje se agrega a la lista de mensajes.
3. Se hace la petición a la API enviando **toda la conversación**, no solo el último mensaje.
4. La promesa queda pendiente y se muestra "pensando…".
5. Llega la respuesta (o un error).
6. Se agrega la respuesta a la conversación, se actualizan los tokens y las métricas.
7. Se guarda todo en el almacenamiento del navegador.

**Cómo verificar:** señala con el dedo en tu dibujo dónde ocurre cada estado de la promesa (pendiente, cumplida, rechazada). Si hay un lugar donde no sabes qué pasa, ahí te falta spec.

**Por qué el punto 3 es el más importante:** la API no recuerda nada. Cada petición empieza de cero, así que **tú** eres quien le recuerda la conversación entera en cada turno. Es la amnesia del servidor (sección 3 del módulo) en acción, y tiene una consecuencia que verás en el Paso 7.


## Paso 3: Decide dónde vive el estado

**Qué haces:** respondes una sola pregunta: *¿necesito estado global?*

Aplica la regla de la pizarra: solo va a la pizarra lo que **varias partes distintas** necesitan. En este proyecto, toda la información vive en una sola pantalla. Con que el componente principal guarde el estado y se lo pase a sus hijos es suficiente.

**La decisión correcta aquí es no usar Context API.** Saber cuándo *no* usar una herramienta es parte del trabajo de un AI Engineer. Si tu IA te propone Context "por si acaso", pregúntale qué problema concreto resuelve. Si no lo tiene, no lo necesitas.

**Cómo verificar:** escribe en una línea por qué tu decisión es correcta. Si no puedes, vuelve a la regla.

## Paso 4: Conoce la API antes de construir nada

**Qué haces:** antes de tocar la interfaz, haces una llamada de prueba, sola, sin pantalla. El objetivo es **leer el menú** del servicio antes de pedir la comida.

Quieres ver con tus propios ojos tres cosas:

1. **Qué pasa cuando te identificas mal.** Cambia un carácter de la clave y mira el error. Debería ser un `401`. Es tu pulsera inválida.
2. **Cómo es una respuesta exitosa.** Abre la respuesta completa y recórrela. ¿Dónde está el texto de la IA? ¿Dónde está el objeto de consumo?
3. **Qué campos trae el consumo.** Mira cuáles hay: tokens de entrada, tokens de salida, total y quizás tiempos. De ahí saldrás tu métrica adicional.

**Dos cosas que debes mirar con atención:**

- Si el modelo que elegiste es de razonamiento, la respuesta puede traer su "pensamiento" mezclado con el texto final. Decide ahora qué vas a mostrar al usuario.
- Fíjate en el tamaño de la respuesta. Va a ser tu "contrato": todo lo que pidas después a la IA se apoya en esta forma.

**Cómo verificar:** guarda un ejemplo de respuesta real en tu proyecto. Será el contexto perfecto para los pasos siguientes: en vez de describirle la respuesta a la IA, se la muestras.


## Paso 5: Diseña la interfaz con datos de mentira

**Qué haces:** usas v0 para generar la pantalla, pero **solo la apariencia**.

**Cómo se lo pides a la IA:**

> "Crea una interfaz de chat con un historial de mensajes (usuario y IA visualmente distintos), un campo de texto con botón de enviar, un botón 'Borrar conversación' y un panel lateral con: tokens de prompt acumulados, tokens de completado acumulados, total y una métrica adicional. Usa datos de ejemplo escritos a mano. No conectes ninguna API ni agregues lógica."

**Por qué separar apariencia y comportamiento:** es context engineering. Una IA que diseña y a la vez conecta datos mezcla responsabilidades, y luego no sabes cuál de las dos está fallando. Con datos falsos, si algo se ve mal es un problema de diseño; cuando conectes lo real, si algo falla es un problema de datos.

**Cómo verificar:** ¿puedes ver los tres estados (cargando, datos, error)? Si la pantalla solo tiene uno, pídele a la IA que muestre los otros dos con datos de ejemplo.


## Paso 6: Conecta en incrementos pequeños

Esta es la parte donde más te tienta pedir todo de una vez. No lo hagas. Cada incremento es **un prompt corto**, con tu spec y, cuando haga falta, la respuesta de ejemplo del Paso 4 como contexto. Y cada uno termina con una verificación antes de pasar al siguiente.

### 6.1 Enviar un mensaje y mostrar la respuesta

> "Con la spec adjunta: cuando el usuario envíe un mensaje, agrégalo a la lista, llama a la API con toda la conversación y agrega la respuesta. Aquí está un ejemplo de respuesta real."

**Verifica:** envías "hola" y aparece la respuesta. Envías una segunda pregunta que dependa de la primera ("¿y de qué te estaba hablando?") y la IA lo recuerda. Si no lo recuerda, no estás enviando el historial completo.

### 6.2 El estado de espera

> "Mientras llega la respuesta, muestra 'pensando…' y deshabilita el botón de enviar."

**Verifica:** el indicador aparece y desaparece. Intenta enviar dos mensajes seguidos muy rápido. ¿Qué pasa? Un buen diseño no deja que eso rompa la conversación.

### 6.3 Los errores

> "Si la API responde con error, muestra un mensaje claro para el usuario, sin detalles técnicos, y deja que pueda volver a intentar."

**Verifica con tres pruebas:** una clave incorrecta, el internet apagado y un mensaje vacío. En los tres casos el usuario debe ver algo comprensible. Si ve una pantalla en blanco o un código raro, falta tratar ese caso.

### 6.4 Tokens acumulados

> "Después de cada respuesta, suma los tokens de prompt, los de completado y el total al acumulado de la sesión y muéstralos en el panel."

**Verifica:** haz tres preguntas y anota los números a mano. El panel debe coincidir con tu suma. **No confíes en que "se ve bien": comprueba la aritmética.**

### 6.5 La métrica adicional

> "Muestra además [la métrica que elegiste] de la última respuesta."

**Verifica:** que cambie con cada respuesta y no se quede con el valor de la primera.

### 6.6 Persistencia

> "Guarda la conversación en el almacenamiento del navegador y cárgala al abrir la página."

**Verifica:** conversas, recargas la página, la conversación sigue ahí. Y ahora la prueba difícil: recarga **varias veces seguidas**. Si en algún momento la conversación desaparece, mira la sección de errores comunes más abajo.

### 6.7 Borrar la conversación

> "Un botón que vacíe los mensajes y limpie el almacenamiento."

**Verifica:** borras, recargas, y todo sigue vacío.

---

## Paso 7: Lo que el panel te enseña

Cuando termines, haz esta prueba: envía 5 mensajes cortos y mira cómo evolucionan los **tokens de prompt**.

Verás que crecen en cada turno, incluso si tus mensajes son siempre igual de cortos. La razón es que en cada petición reenvías la conversación completa, así que cada turno cuesta más que el anterior. **El consumo no crece en línea recta: se acelera.**

Esto es lo que el cliente quería ver con este prototipo, y es una lección real de producto: en una aplicación con IA, el costo de una conversación larga no es la suma de sus mensajes. Piensa qué harías al respecto (resumir la conversación vieja, limitar el historial) y anótalo como mejora futura.

---

## Errores comunes (y cómo detectarlos)

**La conversación desaparece al recargar.** Casi siempre es un problema de orden. Si el código que *guarda* se ejecuta antes que el que *carga*, guarda una lista vacía encima de tu conversación. La pregunta correcta es: *¿qué pasa primero al abrir la página?* Cargar siempre va antes que guardar.

**La IA no recuerda lo que dijiste antes.** Estás enviando solo el último mensaje. Recuerda: el servidor tiene amnesia.

**Los números del panel no coinciden con los tuyos.** Probablemente está reemplazando el valor en vez de sumarlo, o sumando dos veces. Repite la prueba manual del paso 6.4.

**Todo funciona, pero la pantalla se rompe sin internet.** Falta el tercer estado de la promesa. Vuelve al paso 6.3.

**La IA añadió cosas que no pediste.** Una librería extra, un estado global, un SDK. El enunciado dice explícitamente que la llamada debe hacerse con `fetch`, sin librerías. Revisa lo que genera la IA contra tu spec.

---

## Paso 8: Revisa con la rúbrica

Los criterios de evaluación del README son tu lista de revisión. Para cada uno, señala **dónde** del código se cumple y **cómo lo probaste**.

| Criterio | ¿Dónde se cumple? | ¿Cómo lo probé? |
|---|---|---|
| Llamada con identificación y tipo de contenido en cada petición | | |
| Se envía el historial completo en cada llamada | | |
| Estado de carga mientras se espera | | |
| Errores mostrados de forma comprensible | | |
| Estado para mensajes, carga y métricas | | |
| Historial cargado y sincronizado con el almacenamiento | | |
| Tokens acumulados correctamente | | |
| La conversación sobrevive a la recarga y se puede borrar | | |
| Al menos una métrica adicional visible | | |

Si no puedes llenar una fila, ese es tu próximo paso.


## Mejora opcional: poner la clave en la cocina

Cuando tu prototipo funcione, hay una pregunta pendiente: *¿y si la clave no estuviera en el navegador?*

La arquitectura sería esta:

1. El navegador no llama a Groq directamente. Le pide la respuesta a **tu propio servidor** (un Route Handler de Next.js).
2. El servidor tiene la clave guardada como variable **sin** el prefijo público, y es quien llama a Groq.
3. El servidor devuelve al navegador solo lo que necesita: el texto, los tokens y las métricas.

El flujo del dato cambia, pero el resultado visible es el mismo. Es un buen ejercicio para pensar en lo que cambia (la clave deja de ser visible) y en lo que no (el estado, las promesas y la persistencia siguen igual).

**Cómo se lo pides a la IA:**

> "Mueve la llamada a Groq a un Route Handler. La clave debe quedar solo en el servidor. El navegador envía el historial al Route Handler y recibe el texto de la respuesta y los datos de consumo."

Después, revisa en las herramientas del navegador que la clave ya no aparezca por ningún lado.


## Para llevarte

- **Spec primero:** una buena spec es el mejor contexto que puedes darle a la IA.
- **Una cosa a la vez:** apariencia, luego datos; un incremento, una verificación.
- **Conoce la API antes de usarla:** léela con una llamada de prueba, y guarda una respuesta real como contexto.
- **Saber qué no usar:** no todo proyecto necesita estado global.
- **Verifica tú, no la IA:** la aritmética de los tokens, el comportamiento sin internet y la recarga se prueban a mano.
- **El servidor tiene amnesia:** por eso reenvías todo, y por eso el consumo se acelera.
- **Lo secreto va en la cocina:** una clave en el navegador deja de ser secreta.