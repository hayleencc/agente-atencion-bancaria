from logic.conversation_handler import procesar_conversacion
from logic.tools.variables import INICIO_CONVERSACION, FIN_CONVERSACION

def main():
    print(INICIO_CONVERSACION)
    while True:
        user_input = input("user> ").strip().lower()
        if user_input in ["salir", "adiós", "gracias", "hasta luego"]:
            print("agente> "+ FIN_CONVERSACION)
            break
        response = procesar_conversacion(user_input)
        print(f"agente: {response}")


if __name__ == "__main__":
    main()