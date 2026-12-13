# archivo: ventana.py — ejecutar con: python3 ventana.py
import tkinter as tk

contador = {"n": 0}

def al_pulsar():
    contador["n"] += 1
    etiqueta.config(text=f"¡Funciona! Pulsado {contador['n']} vez(ces) 🎉")

ventana = tk.Tk()
ventana.title("Mi ventana")
ventana.geometry("360x200")

etiqueta = tk.Label(ventana, text="Hola, esto es una ventana", font=("Arial", 14))
etiqueta.pack(pady=30)

boton = tk.Button(ventana, text="Púlsame", command=al_pulsar)
boton.pack()

ventana.mainloop()
