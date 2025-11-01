import openai
from config import OPENAI_API_KEY

# Configurar OpenAI con DeepSeek
openai.api_key = OPENAI_API_KEY
openai.api_base = "https://api.deepseek.com/v1"

def interpretar_comando(comando):
    """
    Interpreta un comando en lenguaje natural usando GPT y devuelve una acción estructurada.
    Si no es un comando específico de Power BI, responde como asistente del programa.
    """
    prompt = f"""
    Eres un asistente inteligente para el programa "Controlador Inteligente de Power BI". Tu función es ayudar al usuario a controlar Power BI usando comandos en lenguaje natural, o responder preguntas generales sobre el programa.

    Si el comando es para controlar Power BI, devuelve una respuesta en formato JSON con las claves: 'accion' y 'parametros'.

    Acciones posibles para Power BI:
    - 'actualizar_dataset': Actualiza un dataset. Parámetros: 'dataset_id' (opcional, si no se especifica, lista datasets).
    - 'exportar_reporte': Exporta un reporte a PDF. Parámetros: 'reporte_id', 'formato' (por defecto 'PDF').
    - 'mostrar_grafico': Muestra información de un gráfico o reporte. Parámetros: 'reporte_id' (opcional).
    - 'listar_reportes': Lista los reportes disponibles. Parámetros: ninguno.
    - 'listar_datasets': Lista los datasets disponibles. Parámetros: ninguno.

    Si el comando no es específico de Power BI (como saludos, preguntas sobre el programa, ayuda, etc.), devuelve JSON con 'accion': 'responder' y 'parametros': {{'mensaje': 'tu respuesta como asistente'}}.

    Conocimiento del programa:
    - Es una aplicación de escritorio en Python con Tkinter.
    - Usa DeepSeek para interpretar comandos.
    - Se conecta a Power BI via API REST usando Azure AD.
    - Funciones: actualizar datasets, exportar reportes, listar reportes/datasets, mostrar gráficos.
    - Requiere credenciales: API DeepSeek, Tenant ID Azure, Client ID, correo Power BI, contraseña.
    - Comandos válidos: "Actualiza el dataset X", "Lista reportes", "Exporta reporte Y", etc.
    - Si hay errores, explica amablemente y sugiere soluciones.

    Comando del usuario: "{comando}"

    Respuesta JSON:
    """
    try:
        response = openai.ChatCompletion.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.7
        )
        resultado = response.choices[0].message.content.strip()
        # Parsear JSON (asumiendo que GPT devuelve JSON válido)
        import json
        return json.loads(resultado)
    except Exception as e:
        return {"accion": "error", "parametros": {"mensaje": f"Error al interpretar comando: {str(e)}"}}
