from openai import OpenAI
from dotenv import load_dotenv

from logic.consultas_usuarios import autenticacion_valida
from logic.tools.variables import OPEN_AI_MODEL, SYSTEM_MESSAGE, FIN_CONVERSACION
from logic.tools.tools import FUNCTION_MAP, TOOLS

import os
import json

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

mensajes = [SYSTEM_MESSAGE]

auth_data = {}


def procesar_input_user(user_input: str):
    entrada = user_input.strip()
    return {"role": "user", "content": entrada}

def manejar_tool_call(tool_name, tool_args):
    usuario_id = tool_args.get("usuario_id")
    token = tool_args.get("token")
    
    if tool_name != "consulta_faq": 
        if not autenticacion_valida(usuario_id, token):
            return "Autenticación fallida. Token inválido."

    if tool_name in FUNCTION_MAP:
        return FUNCTION_MAP[tool_name](**tool_args)
    else:
        return {"error": f"Función '{tool_name}' no implementada."}


def procesar_conversacion(user_input: str):
    print(f"Procesando tu pregunta...")
    user_input_formated = procesar_input_user(user_input)

    if isinstance(user_input_formated, str) and user_input_formated==FIN_CONVERSACION:
        return user_input_formated
    
    mensajes.append(user_input_formated)

    response = client.chat.completions.create(
        model=OPEN_AI_MODEL, messages=mensajes, tools=TOOLS, tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls and len(message.tool_calls) > 0:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments)

        resultado = manejar_tool_call(tool_name=tool_name, tool_args=tool_args)
        mensajes.append(
            {
                "role": "function",
                "name": tool_name,
                "content": json.dumps(resultado),
                "tool_call_id": tool_call.id,
            }
        )

        final_response = client.chat.completions.create(
            model=OPEN_AI_MODEL, messages=mensajes
        )
        mensajes.append(final_response.choices[0].message)
        return final_response.choices[0].message.content

    else:
        mensajes.append(message)
        return message.content
