import requests
import msal
import threading
import time
import webbrowser
import config

# Configuración de MSAL para autenticación delegada
SCOPE = ["https://analysis.windows.net/powerbi/api/Dataset.Read.All",
         "https://analysis.windows.net/powerbi/api/Dataset.ReadWrite.All",
         "https://analysis.windows.net/powerbi/api/Report.Read.All",
         "https://analysis.windows.net/powerbi/api/Report.ReadWrite.All",
         "https://analysis.windows.net/powerbi/api/Workspace.Read.All",
         "https://analysis.windows.net/powerbi/api/Workspace.ReadWrite.All"]

def obtener_token():
    """
    Obtiene un token de acceso usando Device Code Flow (funciona mejor con cuentas gratuitas).
    """
    if not config.TENANT_ID or not config.CLIENT_ID:
        raise Exception("Tenant ID y Client ID son requeridos. Configúralos en la aplicación.")

    authority = f"https://login.microsoftonline.com/{config.TENANT_ID}"
    app = msal.PublicClientApplication(config.CLIENT_ID, authority=authority)

    # Intentar obtener token del cache primero
    accounts = app.get_accounts()
    if accounts:
        result = app.acquire_token_silent(SCOPE, account=accounts[0])
        if result and "access_token" in result:
            return result["access_token"]

    # Si no hay token en cache, usar device code flow
    device_flow = app.initiate_device_flow(scopes=SCOPE)
    if "user_code" not in device_flow:
        raise Exception(f"Error al iniciar device flow: {device_flow.get('error_description', 'Desconocido')}")

    print("🔗 Para autenticarte, ve a: https://microsoft.com/devicelogin")
    print(f"📱 Ingresa el código: {device_flow['user_code']}")
    print("⏳ Esperando autenticación...")

    # Abrir navegador automáticamente
    webbrowser.open("https://microsoft.com/devicelogin")

    # Esperar a que el usuario se autentique
    result = app.acquire_token_by_device_flow(device_flow)

    if "access_token" in result:
        return result["access_token"]
    else:
        raise Exception(f"Error de autenticación: {result.get('error_description', 'Desconocido')}")

def refrescar_dataset(dataset_id, token):
    """
    Refresca un dataset en Power BI de forma asíncrona para mayor velocidad.
    """
    def _refrescar():
        url = f"https://api.powerbi.com/v1.0/myorg/datasets/{dataset_id}/refreshes"
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(url, headers=headers, timeout=10)  # Timeout reducido
        return response

    # Ejecutar en thread separado para no bloquear UI
    thread = threading.Thread(target=lambda: _procesar_refresh(_refrescar()))
    thread.daemon = True
    thread.start()
    return "🔄 Iniciando actualización del dataset... (operación en segundo plano)"

def _procesar_refresh(response_func):
    """
    Procesa la respuesta del refresh en segundo plano.
    """
    try:
        response = response_func()
        if response.status_code == 202:
            print("Dataset actualizado correctamente.")
        else:
            print(f"Error al actualizar dataset: {response.text}")
    except Exception as e:
        print(f"Error en actualización: {e}")

def exportar_reporte(reporte_id, formato, token):
    """
    Exporta un reporte de forma optimizada.
    """
    def _exportar():
        url = f"https://api.powerbi.com/v1.0/myorg/reports/{reporte_id}/ExportTo"
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
        data = {"format": formato}
        response = requests.post(url, headers=headers, json=data, timeout=15)
        return response

    thread = threading.Thread(target=lambda: _procesar_export(_exportar()))
    thread.daemon = True
    thread.start()
    return "📊 Iniciando exportación del reporte... (operación en segundo plano)"

def _procesar_export(response_func):
    """
    Procesa la respuesta del export en segundo plano.
    """
    try:
        response = response_func()
        if response.status_code == 202:
            print("Exportación iniciada correctamente.")
        else:
            print(f"Error al exportar reporte: {response.text}")
    except Exception as e:
        print(f"Error en exportación: {e}")

def listar_reportes(token):
    """
    Lista los reportes disponibles con timeout optimizado.
    """
    url = "https://api.powerbi.com/v1.0/myorg/reports"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(url, headers=headers, timeout=8)
        if response.status_code == 200:
            reportes = response.json().get('value', [])
            return [f"{r['name']} (ID: {r['id']})" for r in reportes]
        else:
            return f"Error al listar reportes: {response.text}"
    except requests.exceptions.Timeout:
        return "Timeout al listar reportes. Verifica tu conexión."
    except Exception as e:
        return f"Error al listar reportes: {e}"

def listar_datasets(token):
    """
    Lista los datasets disponibles con timeout optimizado.
    """
    url = "https://api.powerbi.com/v1.0/myorg/datasets"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(url, headers=headers, timeout=8)
        if response.status_code == 200:
            datasets = response.json().get('value', [])
            return [f"{d['name']} (ID: {d['id']})" for d in datasets]
        else:
            return f"Error al listar datasets: {response.text}"
    except requests.exceptions.Timeout:
        return "Timeout al listar datasets. Verifica tu conexión."
    except Exception as e:
        return f"Error al listar datasets: {e}"

def verificar_conexion(token):
    """
    Verifica rápidamente la conexión a Power BI.
    """
    url = "https://api.powerbi.com/v1.0/myorg/datasets"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(url, headers=headers, timeout=5)
        return response.status_code == 200
    except:
        return False
