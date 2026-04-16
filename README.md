**Bienvenido a mi aplicación de escritorio para enviar emails encriptados usando AES.
El proyecto está desarrollado en python, la interfáz gráfica utiliza ttkbootstrap con el tema Vaporwave.**

# La aplicación permite:

- ✍️ Redactar un correo dentro de la app

- 🔐 Encriptarlo usando AES

- 📤 Enviarlo directamente por email (via SMTP)

- 🔓 Desencriptar mensajes previamente cifrados

# 🔧 Tecnologías y librerías utilizadas:

## 🪄 ttkbootstrap (UI principal)
Framework basado en Tkinter con estilos modernos, temas, botones animados y componentes avanzados.
🔗 Wiki: https://github.com/israel-dryer/ttkbootstrap/wiki

## 📨 smtplib (envío de correos)
Librería estándar de Python para enviar emails a través de servidores SMTP.
🔗 Documentación: https://docs.python.org/3/library/smtplib.html

## 🖼️ Pillow (gestión de imágenes)
Usado para cargar, convertir y mostrar imágenes (como el logo animado).
🔗 Docs: https://pillow.readthedocs.io/en/stable/

# 🔐 Método de cifrado:
El cifrado es realizado con la libreria AES_Python, el cuál realiza un cifrado "Old School", 
permite enviar mensajes largos que llegan al correo del destinatario en manera de texto plano, 
este texto puede usarse posteriormente en el programa para ser descencriptado.

## 🖥️ Características principales

> 🧼 Interfaz limpia estilo vaporwave **(ttkbootstrap)**
>
> ⏳ Ventana de carga animada
>
> 📝 Redacción de correos en un editor tipo bloc de notas
>
> 🔐 Cifrado instantáneo
>
> 📬 Ventana dedicada para agregar destinatario
>
> ✔️ Notificaciones tipo Toast
>
> 🔓 Modo de desencriptación independiente
