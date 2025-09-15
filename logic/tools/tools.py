from logic.consultas_usuarios import (
    consulta_faq,
    consultar_cuenta,
    consultar_tarjetas,
    consultar_polizas,
)

TOOLS = [
    {
        "name": "consulta_faq",
        "description": "Busca información sobre preguntas frecuentes del banco.",
        "type": "function",
        "function": {
            "name": "consulta_faq",
            "description": "Recibe una pregunta del usuario y busca en las respuestas de FAQ",
            "parameters": {
                "type": "object",
                "properties": {
                    "pregunta": {
                        "type": "string",
                        "description": "Pregunta del usuario sobre servicios bancarios generales.",
                    }
                },
                "required": ["pregunta"],
            }
        },
    },
    {
        "name": "consultar_cuenta",
        "description": "Obtiene saldo y movimientos de la cuenta bancaria del usuario autenticado correctamente.",
        "type": "function",
        "function": {
            "name": "consultar_cuenta",
            "description": "Proporciona datos de cuenta si usuario está autenticado.",
            "parameters": {
                "type": "object",
                "properties": {
                    "usuario_id": {
                        "type": "string",
                        "description": "Identificador único del usuario",
                    },
                    "token": {
                        "type": "string",
                        "description": "Token de autenticación válido",
                    },
                },
                "required": ["usuario_id", "token"],
            },
        },
    },
    {
        "name": "consultar_tarjetas",
        "type": "function",
        "description": "Obtiene estado, cupo y movimientos de las tarjetas asociadas al usuario autenticado correctamente.",
        "function": {
            "name": "consultar_tarjetas",
            "description": "Retorna información de tarjetas del usuario autenticado.",
            "parameters": {
                "type": "object",
                "properties": {
                    "usuario_id": {
                        "type": "string",
                        "description": "Identificador único del usuario",
                    },
                    "token": {
                        "type": "string",
                        "description": "Token de autenticación válido",
                    },
                },
                "required": ["usuario_id", "token"],
            }
        },
    },
    {
        "type": "function",
        "name": "consultar_polizas",
        "description": "Obtiene estado e información de las pólizas asociadas al usuario autenticado correctamente.",
        "function": {
            "name": "consultar_polizas",
            "description": "Devuelve información de polizas del usuario autenticado.",
            "parameters": {
                "type": "object",
                "properties": {
                    "usuario_id": {
                        "type": "string",
                        "description": "Identificador único del usuario",
                    },
                    "token": {
                        "type": "string",
                        "description": "Token de autenticación válido",
                    },
                },
                "required": ["usuario_id", "token"],
            },            
        }
    },
]

FUNCTION_MAP = {
    "consulta_faq": consulta_faq,
    "consultar_cuenta": consultar_cuenta,
    "consultar_tarjetas": consultar_tarjetas,
    "consultar_polizas": consultar_polizas,
}
