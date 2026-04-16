import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.toast import ToastNotification
import tkinter as tk
from tkinter import filedialog
import time
import threading
from PIL import Image, ImageTk
from email.message import EmailMessage
import smtplib
from AES_Python import AES 
import base64

# CONFIGURACIÓN GLOBAL (Deben ser iguales en emisor y receptor)
# Nota: La llave debe ser de 16, 24 o 32 caracteres para AES
KEY = "00112233445566778899aabbccddeeff" 
IV = "0102030405060708090a0b0c0d0e0f10"

class VentanaCarga(ttk.Toplevel):
    def __init__(self, master, titulo="Procesando...", mensaje="Cifrando..."):
        super().__init__(master)
        self.title(titulo)
        self.geometry("400x250")
        self.resizable(False, False)
        self.center_window()
        self.configure(bg="#1a1a1a")

        contenedor = ttk.Frame(self, bootstyle="dark")
        contenedor.pack(expand=True, fill="both", pady=10)

        self.progress = ttk.Progressbar(
            contenedor, bootstyle="success-striped", mode="determinate", length=280
        )
        self.progress.pack(pady=40)
        
        self.label_text = ttk.Label(contenedor, text=mensaje, bootstyle="light")
        self.label_text.pack()

        threading.Thread(target=self.animar_progreso, daemon=True).start()

    def center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (200)
        y = (self.winfo_screenheight() // 2) - (125)
        self.geometry(f"+{x}+{y}")

    def animar_progreso(self):
        for i in range(101):
            time.sleep(0.02)
            self.progress["value"] = i
        time.sleep(0.3)
        self.destroy()

class VentanaDestinatario(ttk.Toplevel):
    def __init__(self, master, mensaje_cifrado):
        super().__init__(master)
        self.title("Enviar Mensaje Cifrado")
        self.geometry("400x250")
        self.center_window()
        self.mensaje_cifrado = mensaje_cifrado

        ttk.Label(self, text="Correo del destinatario:", font=("Helvetica", 11)).pack(pady=20)
        self.entry_dest = ttk.Entry(self, width=40)
        self.entry_dest.pack(pady=5)

        ttk.Button(self, text="Enviar vía Email", bootstyle="success", command=self.enviar_email).pack(pady=20)

    def center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (200)
        y = (self.winfo_screenheight() // 2) - (125)
        self.geometry(f"+{x}+{y}")

    def enviar_email(self):
        dest = self.entry_dest.get().strip()
        if not dest:
            return

        remitente = "agonzalez901@uvaq.edu.mx"
        pass_app = "TU_APP_PASSWORD_AQUI"  # codigo uso gmail

        try:
            email = EmailMessage()
            email["From"] = remitente
            email["To"] = dest
            email["Subject"] = "MENSAJE CIFRADO AES"
            # Enviamos el contenido cifrado directamente
            email.set_content(f"Has recibido un mensaje cifrado.\n\nCONTENIDO:\n{self.mensaje_cifrado}")

            with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
                smtp.starttls()
                smtp.login(remitente, pass_app)
                smtp.send_message(email)
            
            ToastNotification(title="Éxito", message="Email enviado correctamente", duration=3000).show_toast()
            self.destroy()
        except Exception as e:
            ToastNotification(title="Error", message=f"No se pudo enviar: {e}", alert=True).show_toast()

class VentanaDesencriptacion(ttk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Selector y Desencriptador")
        self.geometry("700x550")
        self.center_window()

        ttk.Label(self, text="Cargar mensaje cifrado", font=("Helvetica", 14, "bold")).pack(pady=10)
        
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Abrir Archivo .txt", bootstyle="info", command=self.cargar_archivo).pack(side=LEFT, padx=5)
        ttk.Button(btn_frame, text="Pegar desde Portapapeles", bootstyle="secondary", command=self.pegar_texto).pack(side=LEFT, padx=5)

        self.txt_area = ttk.Text(self, height=10, width=70)
        self.txt_area.pack(pady=10, padx=20)

        ttk.Button(self, text="DESENCRIPTAR AHORA", bootstyle="success", command=self.ejecutar_descifrado).pack(pady=15)

        ttk.Label(self, text="Resultado:", font=("Helvetica", 10)).pack()
        self.res_area = ttk.Text(self, height=8, width=70, state="disabled")
        self.res_area.pack(pady=5, padx=20)

    def center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (350)
        y = (self.winfo_screenheight() // 2) - (275)
        self.geometry(f"+{x}+{y}")

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt")])
        if ruta:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
                # Intentar limpiar si viene con el formato del email
                if "CONTENIDO:" in contenido:
                    contenido = contenido.split("CONTENIDO:")[1].strip()
                self.txt_area.delete("1.0", tk.END)
                self.txt_area.insert(tk.END, contenido)

    def pegar_texto(self):
        try:
            texto = self.clipboard_get()
            self.txt_area.insert(tk.END, texto)
        except:
            pass

    def ejecutar_descifrado(self):
            cifrado_input = self.txt_area.get("1.0", tk.END).strip()
            if not cifrado_input: return
    
            try:
                # 1. De Base64 a bytes, y luego a string latin-1 para la librería
                datos_binarios = base64.b64decode(cifrado_input)
                datos_para_libreria = datos_binarios.decode('latin-1')
                
                aes = AES(key=KEY, running_mode="CBC", iv=IV)
                
                # 2. Desciframos (obtenemos string latin-1)
                resultado_str = aes.dec(data_string=datos_para_libreria)
                
                # 3. Convertimos de vuelta a los bytes originales y luego a texto legible
                texto_claro = resultado_str.encode('latin-1').decode('utf-8')
                
                self.res_area.config(state="normal")
                self.res_area.delete("1.0", tk.END)
                self.res_area.insert(tk.END, texto_claro)
                self.res_area.config(state="disabled")
            except Exception as e:
                print(f"Error en descifrado: {e}")
                ToastNotification(title="Error", message="Error al descifrar. Verifique los datos.", alert=True).show_toast()

# ========================= INTERFAZ PRINCIPAL =========================

class AppPrincipal:
    def __init__(self):
        self.root = ttk.Window(themename="vapor")
        self.root.title("AES Secure Mailer")
        self.root.geometry("700x500")
        
        ttk.Label(self.root, text="REDACCIÓN DE MENSAJE SEGURO", font=("Helvetica", 16, "bold")).pack(pady=20)
        
        self.entry_msg = ttk.Text(self.root, height=10, width=70)
        self.entry_msg.pack(pady=10)

        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=20)

        ttk.Button(btn_frame, text="CIFRAR Y ENVIAR", bootstyle="success-outline", command=self.proceso_cifrado).pack(side=LEFT, padx=10)
        ttk.Button(btn_frame, text="MODO DESCIFRADOR", bootstyle="info-outline", command=self.abrir_descifrador).pack(side=LEFT, padx=10)

    def proceso_cifrado(self):
            texto = self.entry_msg.get("1.0", tk.END).strip()
            if not texto: return

            v_carga = VentanaCarga(self.root)
            self.root.wait_window(v_carga)

            try:
                aes = AES(key=KEY, running_mode="CBC", iv=IV)

                # 1. Convertimos a UTF-8 (bytes) y luego a un string que acepte ord()
                # Esto evita el error "ord() expected string of length 1, but int found"
                datos_para_libreria = texto.encode('utf-8').decode('latin-1')

                # 2. Ciframos (la librería devuelve un string con caracteres raros)
                raw_cifrado_str = aes.enc(data_string=datos_para_libreria)

                # 3. Convertimos esos caracteres raros a bytes reales y luego a Base64
                raw_cifrado_bytes = raw_cifrado_str.encode('latin-1')
                texto_cifrado_base64 = base64.b64encode(raw_cifrado_bytes).decode('utf-8')

                VentanaDestinatario(self.root, texto_cifrado_base64)
            except Exception as e:
                print(f"Error en cifrado: {e}")

    def abrir_descifrador(self):
        VentanaDesencriptacion(self.root)

if __name__ == "__main__":
    app = AppPrincipal()
    app.root.mainloop()