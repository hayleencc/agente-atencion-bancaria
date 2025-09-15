# Agente Atención Bancaria

Diseño de un agente conversacional basado en LLM que cumpla con:

1. Responder preguntas frecuentes (FAQs) sobre productos y servicios del banco.
2. Consultar información del cliente sobre los siguientes productos:
   - Cuentas
   - Tarjetas
   - Pólizas

## Pre-requisitos:
- Python 3.10 o superior.
- Poetry para la gestión de dependencias y entornos virtuales.

## Configuración de variables de entorno:
Crea un archivo `.env` en la raíz del proyecto con el siguiente contenido:
```
OPENAI_API_KEY="tu_api_key_de_openai"
PINECONE_API_KEY="tu_api_key_de_pinecone"
PINECONE_ENV="tu_entorno_de_pinecone"
```

Reemplaza los valores con tus claves API obtenidas en OpenAI y Pinecone.

## Instalación:

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/hayleencc/agente-atencion-bancaria
   cd agente-atencion-bancaria
   ```
2. Instalar dependencias:
   ```bash
   poetry install
   ```

3. Activar el entorno virtual:

   _En Linux/MacOS:_

   ```bash
   source $(poetry env info --path)/bin/activate
   ```

   _En Windows (usando PowerShell):_

   ```bash
   & $(poetry env info --path)\Scripts\Activate.ps1
   ```

    _En caso de que no funcione el comando anterior puedes activar el entorno virtual con:_
    ```bash
    Invoke-Expression "$(poetry env info --path)\Scripts\Activate.ps1"
    ```

4. Ejecutar el proyecto:

   ```bash
   poetry run python main.py
   ```

5. Seguir las instrucciones en la consola para interactuar con el agente de atención bancaria.

### Desactivar el entorno virtual:
    
```bash
    deactivate
```


## Uso:
Escribe en consola:
```bash
    poetry run python main.py
```

Con esto, el asistente se activará, te dará la bienvenida y podrás preguntar sobre los productos y servicios que ofrece el Banco.
En caso de que las preguntas sean generales, se consultará a la base de conocimientos que contiene información específica (tomada de la página web pública del propio banco).
Puedes hacer preguntas como: 
- ¿qué cuentas ofrecen? 
- ¿qué tipos de préstamos tienen? 
- ¿cómo puedo abrir una cuenta? 
- ¿cómo puedo pagar mi tarjeta? 

En el caso de requerir información sobre tus cuentas, tarjetas o pólizas, el asistente te preguntará por un ID y token de autenticación (simulando que es un código OTP). Luego de validar que el usuario existe y que el token es válido, te mostrará la información que solicitaste.
A modo de prueba, puedes usar los siguientes:
- Id: clt_01
- Token: SME721

Para terminar la conversación puedes escribir "gracias", "salir", "hasta luego", y nuestro agente se despedirá.

## Estructura del proyecto:
El proyecto está compuesto de dos carpetas:
- data: data mockeada para uso y fines del agente
   - clientes_data: data de clientes que poseen productos asociados al banco (tarjetas, cuentas y/o pólizas)
   - faqs_data: preguntas y respuestas frecuentes del banco (obtenidas de la página oficial)
- logic: carpeta que contiene la lógica del asistente, relacionada al procesamiento de la conversación entre el usuario y el asistente.
   - tools: contiene archivos relacionadas a las tools definidas, variables y datos necesarios.