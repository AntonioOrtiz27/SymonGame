from tkinter import *
from tkinter import ttk, simpledialog, messagebox
from gestorJugadores import GestorJugadores
from Juego import Juego

root = Tk()
root.title("SimonDice")
root.geometry("400x400")

GJ = GestorJugadores()

nivel_var = StringVar()

def ingresarNombre():
    nombre = simpledialog.askstring("Ingresar nombre del jugador", "Ingrese su nombre: ")
    nivel = nivel_var.get()

    if nombre and nivel:
        simon = Juego(root, nombre, nivel)
    else:
        messagebox.showerror("Error", "Por favor ingrese un nombre y seleccione un nivel válido.")

def cargarPuntaje():
    GJ.cargar_puntajes("simondice.json")
    GJ.mostrar_puntajes()

def borrarPuntajes():
    GJ.borrar_puntajes("simondice.json")

menu_bar = Menu(root)
archivo_menu = Menu(menu_bar, tearoff=0)

archivo_menu.add_command(label="-" * 30)
archivo_menu.add_command(label="Iniciar juego", command=ingresarNombre)
archivo_menu.add_command(label="Salir", command=root.destroy)
menu_bar.add_cascade(label="Jugar", menu=archivo_menu)

ver_menu = Menu(menu_bar, tearoff=0)

ver_menu.add_command(label="-" * 30)
ver_menu.add_command(label="Ver puntajes", command=cargarPuntaje)
ver_menu.add_command(label="Borrar puntajes", command=borrarPuntajes)
menu_bar.add_cascade(label="Puntuación", menu=ver_menu)

root.config(menu=menu_bar)

frame_nivel = Frame(root)
frame_nivel.pack(pady=20)

Label(frame_nivel, text="Seleccione Nivel:").pack(side=LEFT)

niveles = ["Principiante", "Experto", "Super Experto"]
combobox_nivel = ttk.Combobox(frame_nivel, textvariable=nivel_var, values=niveles)
combobox_nivel.pack(side=LEFT)

root.mainloop()