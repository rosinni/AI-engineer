# Comprender el flujo de datos en el frontend

## Por qué este módulo importa para un AI Engineer

Cuando trabajas con IA para construir una aplicación, tú no tienes que escribir cada línea. Tu trabajo es **decidir cómo se mueve la información** y **explicárselo bien a la IA**: de dónde viene un dato, quién lo guarda, quién lo puede ver y cuándo se actualiza. Si no entiendes ese recorrido, la IA te devolverá código que "funciona" pero que mezcla responsabilidades, pierde datos o se rompe al crecer. Si lo entiendes, puedes pedir lo correcto y revisar lo que te entregan.

Este módulo tiene cinco piezas. Cada una responde a una pregunta:

| Pieza | La pregunta que responde |
|---|---|
| Estado global (Context API) | ¿Dónde vive un dato que muchas pantallas necesitan? |
| Flujo de datos en React y Next.js | ¿Quién produce el dato: el navegador o el servidor? |
| Sesiones | ¿Cómo sabe la aplicación quién eres entre una página y otra? |
| Promesas | ¿Cómo espera la aplicación algo que todavía no llegó? |
| APIs | ¿De dónde traigo datos que no son míos? |

Al final verás que no son cinco temas separados, sino **un solo viaje**: un dato nace en algún lugar, viaja hasta la pantalla y alguien lo recuerda.


## 1. Estado global: la pizarra compartida

El **estado** es la memoria de tu aplicación en un momento dado: ¿el usuario inició sesión?, ¿qué hay en el carrito?, ¿el menú está abierto?

Una aplicación está hecha de piezas (componentes), como un edificio hecho de habitaciones. Por defecto, cada habitación guarda sus propias cosas. El problema aparece cuando **varias habitaciones necesitan la misma información**. Por ejemplo, el nombre del usuario se muestra en la barra superior, en el perfil y en el mensaje de bienvenida.

Hay dos formas de resolverlo:

- **Pasar el dato de mano en mano**: la habitación de arriba se lo da a la siguiente, y esta a la siguiente. Funciona, pero es como pasar un papel por cinco personas para que llegue al fondo de la sala. Si una se olvida, se corta la cadena.
- **Ponerlo en una pizarra a la vista de todos**: quien lo necesita, lo lee. Quien tiene permiso, lo actualiza.

**Context API es esa pizarra.** Es la herramienta que trae React para tener un estado global sin pasar datos de mano en mano.

<img src="../00-assets/img/implementing-the-context.png" width="50%">

### Qué decidir tú (y no la IA)

- ¿Qué datos merecen estar en la pizarra? Regla simple: **solo lo que lo necesitan varias partes** (usuario, tema visual, carrito). Lo que usa una sola pantalla se queda en esa pantalla.
- ¿Quién puede modificarlo? Una pizarra donde todos escriben sin orden se vuelve un caos.

### Cómo verificar que lo entendiste

Elige un dato de tu aplicación y responde: *¿cuántas pantallas lo usan?* Si es una, no es global. Si son tres o más, probablemente sí.

### Cómo se lo pides a la IA

> "Necesito que el usuario autenticado esté disponible en toda la aplicación. Usa Context API. Dime qué datos guarda y qué acciones permite (iniciar y cerrar sesión)."

Fíjate: describes **qué dato** y **qué se puede hacer con él**, no el código.


## 2. Flujo de datos en React y Next.js: ¿quién produce el dato?

Los datos en React viajan en **una sola dirección**: de arriba hacia abajo, desde quien los tiene hacia quien los muestra. Esto hace que sea fácil seguirles el rastro cuando algo falla. Next.js agrega una pregunta nueva: **¿dónde se ejecuta este código?** Hay dos lugares:

- **En el servidor**: es la cocina de un restaurante. Tiene acceso a todo (bases de datos, claves secretas), pero el cliente no ve lo que pasa ahí.
- **En el navegador (cliente)**: es el salón. Aquí está el usuario, hace clic, escribe, ve cosas moverse. Pero **todo lo que esté aquí puede ser visto por cualquiera**.

<img src="../00-assets/img/nextjs-server-client.png" width="50%">


### La regla de oro

> Lo que es secreto o pesado se prepara en la cocina. Lo que es interactivo se resuelve en el salón.

Una clave de una API de pago **nunca** debe estar en el salón. Un botón que cambia de color al hacer clic **no** necesita ir hasta la cocina.

### Un puente entre los dos: los Route Handlers

¿Y si el salón necesita algo que solo la cocina puede dar? Para eso están los **Route Handlers** de Next.js: una ventanilla en el servidor a la que el navegador le pide cosas. El navegador pregunta, el servidor responde con lo justo, y las claves secretas nunca salen de la cocina.

### Cómo verificar que lo entendiste

Para cada dato de tu aplicación, completa la frase: *"Este dato se produce en ____ y se muestra en ____."* Si no puedes completarla, todavía no está claro el flujo.

### Cómo se lo pides a la IA

> "Este componente es interactivo, así que corre en el cliente. Los datos de los productos vienen de la base de datos, así que se obtienen en el servidor. Si el cliente necesita refrescarlos, que lo haga a través de un Route Handler."

## 3. Sesiones: la memoria entre páginas

Internet tiene un defecto de nacimiento: **el servidor no te recuerda**. Cada vez que pides una página es como entrar a una tienda donde el vendedor sufre amnesia total: no sabe si ya estuviste ahí hace un minuto. Entonces, ¿cómo logras que una aplicación sepa que sigues siendo tú después de iniciar sesión?

Con una **sesión**, que funciona como la pulsera de un festival:

1. Demuestras quién eres una sola vez (usuario y contraseña) en la entrada.
2. Te dan una **pulsera** (un identificador de sesión o un token).
3. En cada puerta que cruces, muestras la pulsera. Nadie te vuelve a pedir tus datos.
4. La pulsera **caduca** o se puede **cancelar** (cerrar sesión).

### Lo importante

- La pulsera identifica, pero **no contiene tu información privada**: es solo una referencia.
- Dónde se guarda la pulsera importa mucho para la seguridad. Tú no necesitas memorizar los detalles técnicos, pero sí saber que **es una decisión que debes tomar y pedirle a la IA explícitamente**, porque si no se lo dices, elegirá lo más simple, no lo más seguro.
- Sesión (en el servidor o en el navegador) y estado global (la pizarra) **no son lo mismo**: la sesión es lo que sobrevive cuando recargas la página; la pizarra se borra.

### Cómo verificar que lo entendiste

Inicia sesión en tu aplicación y recarga la página. ¿Sigues dentro? Entonces la sesión funciona. ¿Te saca? La pulsera no se está guardando o no se está mostrando.

### Cómo se lo pides a la IA

> "Quiero que el usuario siga autenticado al recargar la página y que la sesión caduque a las 24 horas. Explícame dónde guardas la información de sesión y por qué."


## 4. Promesas: el ticket del pedido

Pedir un dato a un servidor **toma tiempo**. No es inmediato. Y mientras esperas, la aplicación no se puede quedar congelada.

Una **promesa** es el ticket que te dan en una cafetería: *"Tu café está en preparación. Cuando esté listo, te llamo."* Mientras tanto, tú sigues con tu vida. Y el ticket puede terminar de tres maneras:

- **Pendiente**: sigue en preparación.
- **Cumplida**: tu café llegó.
- **Rechazada**: se acabó el café o hubo un problema.

### Por qué esto cambia lo que ves en pantalla

Una pantalla bien diseñada tiene **tres estados visuales** para cualquier dato que viene de afuera:

1. **Cargando** (mientras el ticket está pendiente).
2. **Con datos** (cuando se cumplió).
3. **Con error** (cuando fue rechazada).

El error más común de una aplicación hecha con IA es **mostrar solo el segundo estado**. Todo funciona perfecto... hasta que internet falla o el servidor se cae, y el usuario ve una pantalla en blanco.

### Cómo verificar que lo entendiste

Apaga tu internet y abre tu aplicación. ¿Muestra un mensaje claro o se rompe? Ahí tienes tu respuesta.

### Cómo se lo pides a la IA

> "Cuando se carguen los productos, muestra un indicador de carga. Si falla, muestra un mensaje de error con opción de reintentar."

## 5. APIs: el menú de otro restaurante

Una **API** es el menú de un servicio que no es tuyo. No te dice cómo cocinan: solo qué puedes pedir, cómo pedirlo y qué te van a traer. Por ejemplo: un servicio de clima ofrece un "menú" donde pides *"el clima de Buenos Aires"* y te responde con temperatura, humedad y viento. No necesitas saber cómo mide el clima.

### Qué debes saber para usar una

1. **Qué puedo pedir** (la documentación es el menú).
2. **Cómo me identifico** (muchas APIs requieren una llave para saber quién pide).
3. **Cómo viene la respuesta**: casi siempre en JSON, que es un formato de datos organizado como un archivador con carpetas dentro de carpetas.
4. **Qué pasa si algo sale mal**: límites de uso, errores, datos que faltan.

### Dónde se conecta con lo anterior

Aquí se cierra el círculo del módulo:

> El **servidor** (sección 2) hace la petición a la **API** (sección 5) usando la llave secreta. La respuesta llega como una **promesa** (sección 4). Cuando se cumple, se guarda en el **estado global** (sección 1) para que todas las pantallas la vean. Y todo esto ocurre para un usuario identificado por su **sesión** (sección 3).

### Cómo verificar que lo entendiste

Lee la documentación de una API pública y responde: *¿qué me devuelve si todo sale bien? ¿Y si no?* Si solo sabes responder la primera, te falta pensar el caso de error.

### Cómo se lo pides a la IA

> "Consulta esta API desde el servidor para no exponer la llave. Devuelve solo los campos que necesito: nombre, precio e imagen."


## El viaje completo de un dato

Imagina una tienda en línea. El usuario abre la página de productos:

<img src="../00-assets/img/online-ecommerce-flow.png" width="50%">

1. Su **sesión** confirma quién es.
2. La aplicación pide los productos y recibe una **promesa**: mientras tanto, muestra "cargando".
3. El **servidor** consulta una **API** con su llave secreta.
4. La respuesta vuelve al navegador y se cumple la promesa.
5. Los productos se guardan en el **estado global**, y todas las pantallas que los necesitan se actualizan.

Cada paso es una decisión de diseño. Y esas decisiones son **tuyas**.


## Lista de verificación del AI Engineer

Antes de pedirle a la IA que construya una funcionalidad, respóndete estas preguntas:

- [ ] ¿Qué datos necesita esta funcionalidad y de dónde vienen?
- [ ] ¿Se producen en el servidor o en el navegador? ¿Alguno es secreto?
- [ ] ¿Más de una pantalla necesita este dato? ¿Debería ser estado global?
- [ ] ¿Necesito saber quién es el usuario? ¿Cómo se mantiene la sesión?
- [ ] ¿Qué ve el usuario mientras carga? ¿Y si falla?
- [ ] ¿Qué me devuelve la API en el mejor caso y en el peor?

Si puedes responder estas seis preguntas, ya puedes dar instrucciones claras. Y una instrucción clara es la diferencia entre una aplicación que funciona hoy y una que sigue funcionando mañana.