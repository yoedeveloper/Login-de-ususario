import tkinter as tk
from dotenv import load_dotenv
import os

load_dotenv()
user_password = os.getenv("USER_PASSWORD")
user_name = os.getenv("USER_NAME")

def capturar_valores():
    Email = entry_email.get()
    contra = entry_contra.get()
    return Email, contra

def validar_credenciales(Email, contra):
    return user_password == contra and user_name == Email

def mostrar_mensaje(valido):
    if valido:
        label = tk.Label(ventana, text=" ACCESO CORRECTO", fg="green")
        label.pack()
    else:
        label = tk.Label(ventana, text="USUARIO O CONTRASEÑA INCORRECTO", fg="red")
        label.pack()

def ejecutar_login():
    Email, contra = capturar_valores()
    valido = validar_credenciales(Email, contra)
    mostrar_mensaje(valido)

ventana = tk.Tk()
ventana.title("LOGIN DE USUARIO")
ventana.geometry("400x400")
label = tk.Label(ventana, text="Bienvenido Usuario", font=("times new roman",20))
label.pack()

label_email = tk.Label(ventana, text="Email", font=("times new roman",19))
label_email.pack()
entry_email = tk.Entry(ventana)  
entry_email.pack()

label_contra = tk.Label(ventana, text="Contraseña", font=("times new roman",19))
label_contra.pack()
entry_contra = tk.Entry(ventana, show="*")  
entry_contra.pack()

confirmar = tk.Button(ventana, text="Confirmar", font=("times new roman",18), command=ejecutar_login)
confirmar.pack()

resultado = tk.Label(ventana, text="", font=("times new roman",15))
resultado.pack()

ventana.mainloop()
