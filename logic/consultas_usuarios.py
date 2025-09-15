from functools import wraps
import json
import os

from logic.pinecone_logic import search_vectors


def cargar_datos_clientes():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = root_dir = os.path.dirname(script_dir)
    file_path = os.path.join(root_dir, "data", "clientes_data.json")

    try:
        with open(file_path, "r") as file:
            data = json.load(file)
            return {cliente["id"]: cliente for cliente in data.get("clientes", [])}
    except FileNotFoundError:
        print("Archivo clientes_data.json no encontrado.")
        return {}
    except json.JSONDecodeError:
        print("Error al decodificar el archivo JSON.")
        return {}


DATA_USERS_DB = cargar_datos_clientes()

def autenticacion_valida(usuario_id, token):
    user = DATA_USERS_DB.get(usuario_id)
    if user:
        token_guardado = user.get("token_sesion")
        return user is not None and token_guardado.lower() == token.lower()
    return False


def consulta_faq(pregunta: str):
    resultados = search_vectors(query=pregunta)
    if resultados:
        return [responses["text"] for responses in resultados]
    return "No existe información sosbre este tema"


def consultar_cuenta(usuario_id: str, token: str):
    if autenticacion_valida(usuario_id=usuario_id, token=token):
        user = DATA_USERS_DB.get(usuario_id)
        if user:
            return user.get("productos", {}).get("cuentas", [])

        return "Usuario no encontrado."


def consultar_tarjetas(usuario_id: str, token: str):
    if autenticacion_valida(usuario_id=usuario_id, token=token):
        user = DATA_USERS_DB.get(usuario_id)
        if user:
            return user.get("productos", {}).get("tarjetas", [])
        return "Usuario no encontrado."


def consultar_polizas(usuario_id: str, token: str):
    if autenticacion_valida(usuario_id=usuario_id, token=token):
        user = DATA_USERS_DB.get(usuario_id)
        if user:
            return user.get("productos", {}).get("polizas", [])
        return "Usuario no encontrado."
