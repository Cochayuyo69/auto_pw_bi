# 🚀 Guía para Configurar Credenciales de Power BI

## Paso 1: Crear una App en Azure Active Directory

### 1.1 Acceder al Portal de Azure
1. Ve a [portal.azure.com](https://portal.azure.com)
2. Inicia sesión con tu cuenta de Azure AD

### 1.2 Registrar una Nueva Aplicación
1. Busca "Azure Active Directory" en la barra de búsqueda
2. Ve a "App registrations" → "New registration"
3. Configura:
   - **Name**: `PowerBI-Assistant-App` (o el nombre que prefieras)
   - **Supported account types**: `Accounts in this organizational directory only`
   - **Redirect URI**: No necesitas configurar uno para este caso

### 1.3 Obtener el Application (Client) ID
Después de crear la app, copia el **Application (client) ID** - este será tu `CLIENT_ID`

### 1.4 Obtener el Tenant ID
1. En Azure AD, ve a "Overview"
2. Copia el **Tenant ID** - este será tu `TENANT_ID`

## Paso 2: Configurar Permisos de API

### 2.1 Agregar Permisos
1. En tu app registrada, ve a "API permissions"
2. Click "Add a permission"
3. Selecciona "Power BI Service"
4. Selecciona permisos delegados:
   - `Dataset.ReadWrite.All`
   - `Report.ReadWrite.All`
   - `Workspace.ReadWrite.All`

### 2.2 Otorgar Consentimiento Admin
1. Click "Grant admin consent for [tu tenant]"
2. Confirma el consentimiento

## Paso 3: Crear un Client Secret

### 3.1 Generar el Secret
1. Ve a "Certificates & secrets"
2. Click "New client secret"
3. Configura:
   - **Description**: `PowerBI-Assistant-Secret`
   - **Expires**: `24 months` (o según prefieras)
4. **IMPORTANTE**: Copia el **Value** inmediatamente (no el Secret ID) - este será tu `CLIENT_SECRET`

⚠️ **Nota**: El Client Secret solo se muestra una vez. Si lo pierdes, deberás crear uno nuevo.

## Paso 4: Configurar Credenciales en la Aplicación

### 4.1 Ejecutar la Aplicación
```bash
python powerbi_ai_controller/main.py
```

### 4.2 Ingresar Credenciales
En la interfaz de la aplicación, ingresa:

- **Tenant ID Azure**: El Tenant ID de Azure AD
- **Client ID App**: El Application (client) ID
- **Correo Power BI**: Tu email corporativo de Power BI
- **Contraseña**: Tu contraseña de Power BI

## Paso 5: Verificar Conexión

1. Haz clic en "🚀 Conectar a Power BI"
2. Si la conexión es exitosa, verás un mensaje de confirmación
3. Prueba comandos como "Lista reportes" o "Lista datasets"

## 🔧 Solución de Problemas

### Error: "Invalid client"
- Verifica que el Client ID sea correcto
- Asegúrate de que la app esté registrada en el mismo tenant

### Error: "Access denied"
- Verifica que tengas permisos de Power BI Pro o Premium
- Confirma que el admin haya otorgado consentimiento

### Error: "Invalid username or password"
- Verifica tu email y contraseña
- Asegúrate de que tu cuenta tenga acceso a Power BI

### Error: "No subscriptions found"
- Necesitas una licencia de Power BI Pro o Premium
- Verifica que tu cuenta esté activa

## 📋 Checklist Final

- ✅ App registrada en Azure AD
- ✅ Tenant ID copiado
- ✅ Client ID copiado
- ✅ Client Secret generado y guardado
- ✅ Permisos de API configurados
- ✅ Consentimiento admin otorgado
- ✅ Credenciales ingresadas en la app
- ✅ Conexión exitosa verificada

¡Tu asistente de Power BI está listo para usar! 🤖✨
