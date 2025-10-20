import os
import requests
import tkinter as tk
import hashlib
from tkinter import messagebox
from dotenv import load_dotenv

load_dotenv()

clienteKey=os.getenv('API_KEY')

def comprobar(usuario,contra):
    #Hashear contraseña
    hash= hashlib.sha1(contra.encode()).hexdigest().upper()
    kAnonimity=hash[:5]
    otraParte=hash[5:]

    #Peticiones a la API
    responseEmail = requests.get(f"https://haveibeenpwned.com/api/v3/breachedaccount/{usuario}", headers={"hibp-api-key": clienteKey, "truncateResponse":"False", "IncludeUnverified":"true"})
    reponseContra = requests.get(f"https://api.pwnedpasswords.com/range/{kAnonimity}", headers={"Add-Padding": "True"})
    dataEmail = responseEmail.json()

    existeContraseña=False

    msg=""

    if responseEmail.status_code==200:
        msg += f"El correo {usuario} fue encontrado en brechas de:\n"
        for i in dataEmail:
            msg += f"-{i['Name']} en {i['BreachDate']}\n"

    for j in reponseContra.text.splitlines():
        otroHash, num= j.split(":")
        if otroHash==otraParte:
            existeContraseña=True
            cant=int(num)
            msg += f"La contraseña ha sido encontrada en filtraciones de seguridad {cant} veces.\n"

    if responseEmail.status_code==200 or existeContraseña :
        messagebox.showwarning("ADVERTENCIA",msg)
    else:
        messagebox.showinfo("Tus credenciales son seguras.\nNo aparecen en ninguna filtración.\n")

#Interfaz gráfica
ventana = tk.Tk()

tk.Label(ventana, text="Email:").grid(row=0, column=0)
email = tk.Entry(ventana)
email.grid(row=0, column=1)
 
tk.Label(ventana, text="password:").grid(row=1, column=0)
password = tk.Entry(ventana, show="*")
password.grid(row=1, column=1)

btnComprobar = tk.Button(ventana, text="Comprobar", command=lambda:comprobar(email.get(),password.get())).grid(row=3, column=0, columnspan=2)
 
ventana.mainloop()