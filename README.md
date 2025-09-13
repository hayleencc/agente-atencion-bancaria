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