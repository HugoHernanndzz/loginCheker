import os
import requests
import tkinter as tk
import hashlib
from tkinter import messagebox

def comprobar(contra):
    #Hashear contraseña
    hash= hashlib.sha1(contra.encode()).hexdigest().upper()
    kAnonimity=hash[:5]
    otraParte=hash[5:]

    #Peticiones a la API
    reponseContra = requests.get(f"https://api.pwnedpasswords.com/range/{kAnonimity}", headers={"Add-Padding": "True"})

    existeContraseña=False

    msg=""

    for j in reponseContra.text.splitlines():
        otroHash, num= j.split(":")
        if otroHash==otraParte:
            existeContraseña=True
            cant=int(num)
            msg += f"La contraseña ha sido encontrada en filtraciones de seguridad {cant} veces.\n"

    if existeContraseña :
        messagebox.showwarning("ADVERTENCIA",msg)
    else:
        messagebox.showinfo("Tus credenciales son seguras","No aparecen en ninguna filtración.")

#Interfaz gráfica
ventana = tk.Tk()
 
tk.Label(ventana, text="password:").grid(row=1, column=0)
password = tk.Entry(ventana, show="*")
password.grid(row=1, column=1)

btnComprobar = tk.Button(ventana, text="Comprobar", command=lambda:comprobar(password.get())).grid(row=3, column=0, columnspan=2)
 
ventana.mainloop()