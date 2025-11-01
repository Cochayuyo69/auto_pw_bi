# Controlador Inteligente de Power BI con IA

Este programa permite controlar Power BI usando comandos en lenguaje natural, interpretados por IA (OpenAI GPT), y ejecutados a través de la API REST de Power BI.

## Requisitos

- Cuenta gratuita de Power BI.
- Clave API de OpenAI (obtén en https://platform.openai.com/api-keys).
- App registrada en Azure AD para acceso a Power BI API.

## Instalación

1. Clona o descarga este proyecto.
2. Instala las dependencias: `pip install -r requirements.txt`.
3. Registra una app en Azure AD:
   - Ve a https://portal.azure.com/#blade/Microsoft_AAD_RegisteredApps/ApplicationsListBlade.
   - Crea una nueva app, agrega permisos para Power BI (Power BI Service > ReadWrite.All).
   - Copia el Client ID y Tenant ID.

## Uso

1. Ejecuta `python main.py`.
2. Ingresa tus credenciales cuando se soliciten.
3. Escribe comandos en lenguaje natural, como:
   - "Actualiza el dataset de ventas"
   - "Lista los reportes"
   - "Exporta el informe a PDF"
4. El programa interpretará y ejecutará la acción, mostrando el resultado.

## Limitaciones

- Las cuentas gratuitas de Power BI tienen restricciones en exportaciones y refrescos automáticos.
- Asegúrate de que tu app de Azure tenga los permisos correctos.

## Archivos

- `main.py`: Script principal.
- `ai_interpreter.py`: Interpreta comandos con IA.
- `powerbi_api.py`: Maneja llamadas a la API de Power BI.
- `config.py`: Configuración de credenciales.
- `requirements.txt`: Dependencias.
