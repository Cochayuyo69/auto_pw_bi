import customtkinter as ctk
from tkinter import messagebox, Tk, ttk, BOTH, X, LEFT, RIGHT, END, DISABLED, NORMAL, W, E, BOTTOM
from ai_interpreter import interpretar_comando
from powerbi_api import obtener_token, refrescar_dataset, exportar_reporte, listar_reportes, listar_datasets
import config
import datetime

# Configurar CustomTkinter
ctk.set_appearance_mode("dark")  # Modo oscuro
ctk.set_default_color_theme("blue")  # Tema azul

class PowerBIControllerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Power BI AI Assistant")
        self.root.geometry("1200x900")
        self.root.resizable(True, True)

        # Paleta de colores moderna con gradientes
        self.primary_color = '#6366f1'      # Indigo moderno
        self.accent_color = '#10b981'       # Verde esmeralda
        self.background_dark = '#0a0a0a'    # Negro profundo
        self.surface_color = '#1a1a1a'      # Gris muy oscuro
        self.card_color = '#2a2a2a'         # Gris oscuro
        self.text_primary = '#ffffff'       # Blanco puro
        self.text_secondary = '#b0b0b0'     # Gris claro
        self.border_color = '#404040'       # Gris medio
        self.gradient_start = '#1e1e1e'     # Gradiente inicio
        self.gradient_end = '#0f0f0f'       # Gradiente fin

        self.root.configure(bg=self.background_dark)

        # Estilo minimalista moderno
        style = ttk.Style()
        style.theme_use('clam')

        # Crear widgets con CustomTkinter para mejor diseño
        # Frame principal con gradiente
        main_frame = ctk.CTkFrame(root, fg_color=self.background_dark, corner_radius=0)
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        # Header con gradiente
        header_frame = ctk.CTkFrame(main_frame, fg_color=self.gradient_start, corner_radius=15)
        header_frame.pack(fill=X, pady=(0, 20))

        # Título principal con efecto glow
        title_label = ctk.CTkLabel(header_frame, text="🤖 Power BI AI Assistant",
                                  font=ctk.CTkFont(size=36, weight="bold"),
                                  text_color=self.primary_color)
        title_label.pack(anchor='w', padx=30, pady=(20, 5))

        # Subtítulo con gradiente de texto
        subtitle_label = ctk.CTkLabel(header_frame, text="Inteligencia Artificial para Power BI",
                                     font=ctk.CTkFont(size=16),
                                     text_color=self.text_secondary)
        subtitle_label.pack(anchor='w', padx=30, pady=(0, 20))

        # Frame para credenciales con efecto glassmorphism
        self.cred_frame = ctk.CTkFrame(main_frame, fg_color=self.card_color,
                                      corner_radius=15, border_width=1,
                                      border_color=self.border_color)
        self.cred_frame.pack(pady=(0, 20), fill=X)

        # Etiqueta del frame
        cred_title = ctk.CTkLabel(self.cred_frame, text="🔐 Configuración Azure AD",
                                 font=ctk.CTkFont(size=14, weight="bold"),
                                 text_color=self.text_primary)
        cred_title.pack(anchor='w', padx=20, pady=(15, 10))

        # Campos de entrada modernos
        tenant_label = ctk.CTkLabel(self.cred_frame, text="Tenant ID:",
                                   font=ctk.CTkFont(size=12, weight="bold"),
                                   text_color=self.text_primary)
        tenant_label.pack(anchor='w', padx=20, pady=(0, 5))

        self.tenant_entry = ctk.CTkEntry(self.cred_frame, placeholder_text="Ingresa tu Tenant ID",
                                        font=ctk.CTkFont(size=11),
                                        fg_color=self.surface_color,
                                        border_color=self.border_color,
                                        text_color=self.text_primary)
        self.tenant_entry.pack(fill=X, padx=20, pady=(0, 15))

        client_label = ctk.CTkLabel(self.cred_frame, text="Client ID:",
                                   font=ctk.CTkFont(size=12, weight="bold"),
                                   text_color=self.text_primary)
        client_label.pack(anchor='w', padx=20, pady=(0, 5))

        self.client_entry = ctk.CTkEntry(self.cred_frame, placeholder_text="Ingresa tu Client ID",
                                        font=ctk.CTkFont(size=11),
                                        fg_color=self.surface_color,
                                        border_color=self.border_color,
                                        text_color=self.text_primary)
        self.client_entry.pack(fill=X, padx=20, pady=(0, 20))

        # Botón de conexión con gradiente
        self.connect_button = ctk.CTkButton(self.cred_frame, text="🔗 Conectar a Power BI",
                                           command=self.conectar,
                                           font=ctk.CTkFont(size=13, weight="bold"),
                                           fg_color=self.primary_color,
                                           hover_color="#4f46e5",
                                           height=45, corner_radius=10)
        self.connect_button.pack(fill=X, padx=20, pady=(0, 20))

        # Ocultar campos de usuario/contraseña para Device Code Flow
        self.user_entry = None
        self.pass_entry = None

        # Frame principal para chat con CustomTkinter
        self.chat_frame = ctk.CTkFrame(main_frame, fg_color=self.card_color,
                                      corner_radius=15, border_width=1,
                                      border_color=self.border_color)
        self.chat_frame.pack(fill=BOTH, expand=True)

        # Etiqueta del chat
        chat_title = ctk.CTkLabel(self.chat_frame, text="💬 Chat con IA",
                                 font=ctk.CTkFont(size=14, weight="bold"),
                                 text_color=self.text_primary)
        chat_title.pack(anchor='w', padx=20, pady=(15, 10))

        # Indicador de estado moderno
        self.status_frame = ctk.CTkFrame(self.chat_frame, fg_color=self.surface_color,
                                        corner_radius=8, height=35)
        self.status_frame.pack(fill=X, padx=20, pady=(0, 15))

        self.status_icon = ctk.CTkLabel(self.status_frame, text="🔴",
                                       font=ctk.CTkFont(size=14))
        self.status_icon.pack(side=LEFT, padx=(15, 8))

        self.status_label = ctk.CTkLabel(self.status_frame, text="Desconectado - Configura credenciales",
                                        font=ctk.CTkFont(size=11),
                                        text_color=self.text_secondary)
        self.status_label.pack(side=LEFT)

        # Área de chat con scroll moderno
        chat_container = ctk.CTkScrollableFrame(self.chat_frame, fg_color=self.background_dark,
                                               corner_radius=10)
        chat_container.pack(fill=BOTH, expand=True, padx=20, pady=(0, 15))

        # Frame para mensajes
        self.messages_frame = ctk.CTkFrame(chat_container, fg_color=self.background_dark,
                                          corner_radius=0)
        self.messages_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        # Frame para entrada de mensajes moderno
        input_frame = ctk.CTkFrame(self.chat_frame, fg_color=self.surface_color,
                                  corner_radius=10, height=60)
        input_frame.pack(fill=X, padx=20, pady=(0, 20))

        # Campo de entrada moderno
        self.message_text = ctk.CTkTextbox(input_frame, font=ctk.CTkFont(size=11),
                                          fg_color=self.surface_color,
                                          text_color=self.text_primary,
                                          wrap="word", state="disabled")
        self.message_text.pack(side=LEFT, fill=BOTH, expand=True, padx=(15, 10), pady=10)
        self.message_text.insert("0.0", "Escribe tu mensaje...")
        self.message_text.bind("<Return>", self._handle_enter)
        self.message_text.bind("<KeyRelease>", self._adjust_text_height)
        self.message_text.bind('<FocusIn>', lambda e: self._clear_placeholder_text())
        self.message_text.bind('<FocusOut>', lambda e: self._restore_placeholder_text())

        # Botón para enviar mensaje moderno
        self.send_button = ctk.CTkButton(input_frame, text="📤", command=self.enviar_mensaje,
                                        font=ctk.CTkFont(size=12, weight="bold"),
                                        fg_color=self.primary_color,
                                        hover_color="#4f46e5",
                                        width=40, height=40, corner_radius=8,
                                        state="disabled")
        self.send_button.pack(side=RIGHT, padx=(0, 15), pady=10)

        # Variable para almacenar el token
        self.token = None
        self.conectado = False
        self.placeholder_active = True

        # Mensaje de bienvenida mejorado
        self.agregar_mensaje("🤖 Asistente",
                           "¡Hola! Soy tu asistente inteligente para Power BI.\n\n"
                           "Para comenzar:\n"
                           "1. Configura tus credenciales de Azure y Power BI arriba\n"
                           "2. Haz clic en 'Conectar a Power BI'\n"
                           "3. Una vez conectado, puedes chatear conmigo usando comandos como:\n"
                           "   • 'Lista reportes'\n"
                           "   • 'Actualiza dataset X'\n"
                           "   • 'Hola' (para preguntas generales)\n\n"
                           "¡Estoy aquí para ayudarte! 🚀")

    def conectar(self):
        # Obtener valores de los campos (API DeepSeek hardcodeada)
        config.OPENAI_API_KEY = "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"
        config.TENANT_ID = self.tenant_entry.get().strip()
        config.CLIENT_ID = self.client_entry.get().strip()

        if not all([config.TENANT_ID, config.CLIENT_ID]):
            messagebox.showerror("Error", "Tenant ID y Client ID son obligatorios.")
            return

        # Limpiar campos y deshabilitar
        self.tenant_entry.config(state=DISABLED)
        self.client_entry.config(state=DISABLED)
        self.connect_button.config(state=DISABLED)

        # Actualizar indicador de estado
        self.status_icon.config(text="🟡", fg='#f39c12')
        self.status_label.config(text="Conectando...")

        # Intentar autenticación con Device Code Flow
        self.agregar_mensaje("🤖 Asistente", "🔗 Iniciando autenticación con Power BI...\n\nSe abrirá tu navegador para autenticarte.")

        try:
            self.token = obtener_token()
            # Verificar conexión rápidamente
            from powerbi_api import verificar_conexion
            if verificar_conexion(self.token):
                self.agregar_mensaje("🤖 Asistente", "✅ ¡Autenticación exitosa! Conectado a Power BI.\n\nComandos disponibles:\n• 'Lista reportes' - Ver reportes disponibles\n• 'Lista datasets' - Ver datasets disponibles\n• 'Actualiza dataset [ID]' - Refrescar un dataset\n• 'Exporta reporte [ID]' - Exportar a PDF\n• 'Hola' - Preguntas generales")
                self.conectado = True
                # Actualizar indicador de estado
                self.status_icon.config(text="🟢", fg='#27ae60')
                self.status_label.config(text="Conectado a Power BI")
                # Habilitar chat
                self.message_text.config(state=NORMAL)
                self.send_button.config(state=NORMAL)
            else:
                raise Exception("No se pudo verificar la conexión a Power BI")
        except Exception as e:
            error_msg = str(e)
            if "consent" in error_msg.lower() or "admin" in error_msg.lower():
                self.agregar_mensaje("🤖 Asistente", f"❌ Error de permisos: {error_msg}\n\nSolución:\n1. Ve a Azure AD → App registrations → Tu app\n2. API permissions → Grant admin consent\n3. Si no puedes, usa una cuenta con Power BI Pro")
            else:
                self.agregar_mensaje("🤖 Asistente", f"❌ Error de conexión: {error_msg}\n\nVerifica:\n• Credenciales de Azure AD\n• Conexión a internet\n• Que tengas Power BI")
            messagebox.showerror("Error", f"Error de autenticación: {e}")
            # Actualizar indicador de estado
            self.status_icon.config(text="🔴", fg='#dc3545')
            self.status_label.config(text="Error de conexión")
            # Rehabilitar campos si falla
            self.tenant_entry.config(state=NORMAL)
            self.client_entry.config(state=NORMAL)
            self.connect_button.config(state=NORMAL)

    def clear_placeholder(self, event, placeholder_text):
        """Limpia el placeholder cuando el usuario hace foco en el campo"""
        if event.widget.get() == placeholder_text:
            event.widget.delete(0, END)
            event.widget.config(fg='#f0f6fc')

    def restore_placeholder(self, event, placeholder_text):
        """Restaura el placeholder si el campo está vacío"""
        if not event.widget.get():
            event.widget.insert(0, placeholder_text)
            event.widget.config(fg='#8b949e')

    def on_hover(self, event, hover_color):
        """Cambia el color del botón al hacer hover"""
        event.widget.config(bg=hover_color)

    def on_leave(self, event, leave_color):
        """Restaura el color del botón al salir del hover"""
        event.widget.config(bg=leave_color)

    def agregar_mensaje(self, remitente, mensaje):
        """Agrega un mensaje al chat con CustomTkinter"""
        # Crear frame para el mensaje
        message_frame = ctk.CTkFrame(self.messages_frame, fg_color=self.background_dark, corner_radius=10)
        message_frame.pack(fill=X, pady=(0, 8))

        # Determinar si es usuario o asistente
        if "Tú" in remitente:
            # Mensaje del usuario (derecha, primary color)
            bg_color = self.primary_color
            fg_color = self.text_primary
            align = 'e'  # derecha
            avatar = "👤"
        else:
            # Mensaje del asistente (izquierda, surface color)
            bg_color = self.surface_color
            fg_color = self.text_primary
            align = 'w'  # izquierda
            avatar = "🤖"

        # Frame interno para el mensaje
        inner_frame = ctk.CTkFrame(message_frame, fg_color=self.background_dark, corner_radius=0)
        inner_frame.pack(anchor=align, padx=5, pady=5)

        # Avatar
        avatar_label = ctk.CTkLabel(inner_frame, text=avatar, font=ctk.CTkFont(size=16))
        avatar_label.pack(side=LEFT if align == 'w' else RIGHT, padx=(0, 10))

        # Contenedor del mensaje
        bubble_frame = ctk.CTkFrame(inner_frame, fg_color=bg_color, corner_radius=15)
        bubble_frame.pack(side=LEFT if align == 'w' else RIGHT)

        # Texto del mensaje
        message_label = ctk.CTkLabel(bubble_frame, text=mensaje.replace('\n', '\n\n'),
                                    font=ctk.CTkFont(size=11), text_color=fg_color,
                                    wraplength=600, justify=LEFT)
        message_label.pack(padx=15, pady=10)

        # Timestamp sutil
        timestamp = datetime.datetime.now().strftime("%H:%M")
        time_label = ctk.CTkLabel(inner_frame, text=timestamp,
                                 font=ctk.CTkFont(size=9),
                                 text_color=self.text_secondary)
        time_label.pack(side=BOTTOM, padx=(45, 0) if align == 'w' else (0, 45))

        # Auto-scroll al final (CTkScrollableFrame maneja esto automáticamente)

    def enviar_mensaje(self, event=None):
        mensaje = self.message_text.get("1.0", END).strip()
        if not mensaje:
            return

        self.message_text.delete(1.0, END)
        self.agregar_mensaje("👤 Tú", mensaje)

        if mensaje.lower() == 'salir':
            self.root.quit()
            return

        # Interpretar mensaje con IA
        interpretacion = interpretar_comando(mensaje)
        accion = interpretacion.get('accion')
        parametros = interpretacion.get('parametros', {})

        # Ejecutar acción correspondiente
        try:
            if accion == 'actualizar_dataset':
                dataset_id = parametros.get('dataset_id')
                if not dataset_id:
                    datasets = listar_datasets(self.token)
                    if isinstance(datasets, list):
                        self.agregar_mensaje("🤖 Asistente", f"Datasets disponibles: {', '.join(datasets)}")
                    else:
                        self.agregar_mensaje("🤖 Asistente", datasets)
                else:
                    resultado = refrescar_dataset(dataset_id, self.token)
                    self.agregar_mensaje("🤖 Asistente", resultado)
            elif accion == 'exportar_reporte':
                reporte_id = parametros.get('reporte_id')
                formato = parametros.get('formato', 'PDF')
                if reporte_id:
                    resultado = exportar_reporte(reporte_id, formato, self.token)
                    self.agregar_mensaje("🤖 Asistente", resultado)
                else:
                    self.agregar_mensaje("🤖 Asistente", "Especifica un ID de reporte para exportar.")
            elif accion == 'mostrar_grafico':
                reporte_id = parametros.get('reporte_id')
                if reporte_id:
                    self.agregar_mensaje("🤖 Asistente", f"Mostrando información del reporte {reporte_id}. (Implementación básica)")
                else:
                    reportes = listar_reportes(self.token)
                    if isinstance(reportes, list):
                        self.agregar_mensaje("🤖 Asistente", f"Reportes disponibles: {', '.join(reportes)}")
                    else:
                        self.agregar_mensaje("🤖 Asistente", reportes)
            elif accion == 'listar_reportes':
                reportes = listar_reportes(self.token)
                if isinstance(reportes, list):
                    self.agregar_mensaje("🤖 Asistente", f"Reportes disponibles: {', '.join(reportes)}")
                else:
                    self.agregar_mensaje("🤖 Asistente", reportes)
            elif accion == 'listar_datasets':
                datasets = listar_datasets(self.token)
                if isinstance(datasets, list):
                    self.agregar_mensaje("🤖 Asistente", f"Datasets disponibles: {', '.join(datasets)}")
                else:
                    self.agregar_mensaje("🤖 Asistente", datasets)
            elif accion == 'responder':
                self.agregar_mensaje("🤖 Asistente", parametros.get('mensaje', 'Respuesta del asistente.'))
            elif accion == 'error':
                self.agregar_mensaje("🤖 Asistente", parametros.get('mensaje', 'Error desconocido.'))
            else:
                self.agregar_mensaje("🤖 Asistente", "Lo siento, no entendí ese comando. Prueba con 'Lista reportes' o 'Actualiza dataset X'.")
        except Exception as e:
            self.agregar_mensaje("🤖 Asistente", f"Error al procesar: {e}")

    def _on_mousewheel(self, event):
        """Maneja el scroll del mouse en el canvas del chat"""
        self.chat_canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def _handle_enter(self, event):
        """Maneja la tecla Enter en el campo de texto"""
        if event.state & 0x1:  # Shift + Enter para nueva línea
            return
        else:
            self.enviar_mensaje()
            return "break"

    def _adjust_text_height(self, event=None):
        """Ajusta la altura del campo de texto según el contenido"""
        content = self.message_text.get("1.0", END).strip()
        lines = content.count('\n') + 1
        if lines > 5:  # Máximo 5 líneas
            lines = 5
        self.message_text.config(height=lines)

    def _clear_placeholder_text(self):
        """Limpia el placeholder cuando el usuario hace foco"""
        if self.placeholder_active:
            self.message_text.delete(1.0, END)
            self.message_text.config(fg='#000000')
            self.placeholder_active = False

    def _restore_placeholder_text(self):
        """Restaura el placeholder si el campo está vacío"""
        content = self.message_text.get(1.0, END).strip()
        if not content:
            self.message_text.insert(1.0, "Escribe un mensaje...")
            self.message_text.config(fg='#8e8ea0')
            self.placeholder_active = True

    def _on_send_hover(self, event, color):
        """Cambia el color del botón enviar al hacer hover"""
        event.widget.config(bg=color)

    def _on_send_leave(self, event, color):
        """Restaura el color del botón enviar al salir del hover"""
        event.widget.config(bg=color)

def main():
    root = Tk()
    app = PowerBIControllerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
