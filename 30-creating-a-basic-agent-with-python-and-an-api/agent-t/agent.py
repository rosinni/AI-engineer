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



# import json
# from dotenv import load_dotenv
# from groq import Groq

# load_dotenv()
# client = Groq()
# MODELO = "openai/gpt-oss-120b"
# MAX_PASOS = 5

# PEDIDOS = {
#     "A-102": {"estado": "en camino", "producto_usd": 40.0, "envio_usd": 7.5},
#     "B-205": {"estado": "entregado", "producto_usd": 15.0, "envio_usd": 3.0},
# }


# # ---------- 1. Funciones reales ----------
# def consultar_pedido(pedido_id):
#     return PEDIDOS.get(pedido_id.upper(), {"error": "Pedido no encontrado"})


# def sumar(montos):
#     return {"total": round(sum(montos), 2)}


# FUNCIONES = {"consultar_pedido": consultar_pedido, "sumar": sumar}


# # ---------- 2. Descripciones para el modelo ----------
# def herramienta(nombre, descripcion, propiedades):
#     return {
#         "type": "function",
#         "function": {
#             "name": nombre,
#             "description": descripcion,
#             "parameters": {
#                 "type": "object",
#                 "properties": propiedades,
#                 "required": list(propiedades),
#             },
#         },
#     }


# HERRAMIENTAS = [
#     herramienta(
#         "consultar_pedido",
#         "Devuelve estado y montos en USD de un pedido, por ejemplo A-102.",
#         {"pedido_id": {"type": "string"}},
#     ),
#     herramienta(
#         "sumar",
#         "Suma una lista de montos. Úsala para calcular totales.",
#         {"montos": {"type": "array", "items": {"type": "number"}}},
#     ),
# ]


# # ---------- 3. Ejecutar de forma segura ----------
# def ejecutar(nombre, argumentos_json):
#     try:
#         argumentos = json.loads(argumentos_json)
#         return FUNCIONES[nombre](**argumentos)
#     except Exception as error:
#         # El error vuelve al modelo para que pueda corregirse
#         return {"error": str(error)}


# # ---------- 4. El ciclo ----------
# def agente(mensajes):
#     for paso in range(MAX_PASOS):
#         respuesta = client.chat.completions.create(
#             model=MODELO, messages=mensajes, tools=HERRAMIENTAS
#         )
#         mensaje = respuesta.choices[0].message

#         # Sin herramientas: es la respuesta final
#         if not mensaje.tool_calls:
#             mensajes.append({"role": "assistant", "content": mensaje.content})
#             return mensaje.content

#         # Guardar lo que pidió el modelo
#         mensajes.append({
#             "role": "assistant",
#             "tool_calls": [t.model_dump() for t in mensaje.tool_calls],
#         })

#         # Ejecutar cada herramienta y devolver el resultado
#         for llamada in mensaje.tool_calls:
#             nombre = llamada.function.name
#             resultado = ejecutar(nombre, llamada.function.arguments)
#             print(f"  🔧 {nombre}({llamada.function.arguments}) → {resultado}")
#             mensajes.append({
#                 "role": "tool",
#                 "tool_call_id": llamada.id,
#                 "content": json.dumps(resultado, ensure_ascii=False),
#             })

#     return "No pude terminar la tarea dentro del límite de pasos."


# # ---------- 5. Conversación ----------
# def main():
#     mensajes = [{
#         "role": "system",
#         "content": (
#             "Eres el asistente de una tienda. Respondes en español. "
#             "Usa las herramientas para obtener datos y nunca los inventes."
#         ),
#     }]
#     while True:
#         texto = input("\nTú: ")
#         if texto.lower() == "salir":
#             break
#         mensajes.append({"role": "user", "content": texto})
#         print("Agente:", agente(mensajes))


# if __name__ == "__main__":
#     main()