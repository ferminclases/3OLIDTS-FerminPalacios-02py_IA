import tkinter as tk
from tkinter import ttk

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Formulario Estilizado")
ventana.geometry("600x400")
ventana.configure(bg="#2C3E50")  # Fondo oscuro elegante

# Estilo personalizado para widgets ttk
estilo = ttk.Style()
estilo.theme_use("clam")  # Tema base
estilo.configure("TLabel", background="#2C3E50", foreground="white", font=("Segoe UI", 12))
estilo.configure("TButton", background="#1ABC9C", foreground="white", font=("Segoe UI", 10), padding=6)
estilo.map("TButton", background=[("active", "#16A085")])
estilo.configure("TEntry", padding=5)

# T?tulo grande
titulo = ttk.Label(ventana, text="Bienvenido al Formulario", font=("Segoe UI", 18, "bold"))
titulo.place(x=150, y=30)

# Etiqueta de nombre
etiqueta1 = ttk.Label(ventana, text="Ingrese su nombre:")
etiqueta1.place(x=150, y=100)

# Campo de entrada
entrada = ttk.Entry(ventana, width=30)
entrada.place(x=150, y=130)

# Etiqueta para mostrar el resultado
resultado = ttk.Label(ventana, text="", font=("Segoe UI", 12, "italic"))
resultado.place(x=150, y=250)

# Funci?n aceptar
def aceptar():
    nombre = entrada.get()
    if nombre.strip():
        resultado.config(text=f"?Hola, {nombre}! ??", foreground="#1ABC9C")
    else:
        resultado.config(text="Por favor, ingresa tu nombre.", foreground="red")

# Funci?n cancelar
def cancelar():
    ventana.destroy()

# Botones
btnAceptar = ttk.Button(ventana, text="Aceptar", command=aceptar)
btnAceptar.place(x=150, y=180, width=100)

btnCancelar = ttk.Button(ventana, text="Cancelar", command=cancelar)
btnCancelar.place(x=280, y=180, width=100)

# Ejecutar ventana
ventana.mainloop()

