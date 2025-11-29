from Jugador import Jugador
from tkinter import Toplevel, ttk, END, messagebox
import json

class GestorJugadores:
    def __init__(self):
        self.__jugadores = []

    def cargar_puntajes(self, archivo):
        try:
            with open(archivo, "r") as file:
                puntajes = json.load(file)
                for dato in puntajes:
                    jugador = Jugador(dato["jugador"], dato["puntuacion"], dato["nivel"], dato["fecha"], dato["hora"])
                    self.__jugadores.append(jugador)
            self.__jugadores.sort(reverse=True)
        except FileNotFoundError:
            print(f"El archivo {archivo} no fue encontrado.")
        except json.JSONDecodeError:
            print(f"Error al decodificar JSON en el archivo {archivo}.")

    def mostrar_puntajes(self):
        Puntajes = Toplevel()
        Puntajes.title("Galería de Puntajes")
        Puntajes.configure(bg="#f0f0f0")

        treeview = ttk.Treeview(Puntajes, show="headings")
        treeview.pack(expand=True, fill='both')

        treeview["columns"] = ("Jugador", "Puntuación", "Nivel", "Fecha", "Hora")
        treeview.heading("Jugador", text="Jugador")
        treeview.heading("Puntuación", text="Puntuación")
        treeview.heading("Nivel", text="Nivel")
        treeview.heading("Fecha", text="Fecha")
        treeview.heading("Hora", text="Hora")

        for jugador in self.__jugadores:
            treeview.insert("", END, values=(jugador.getNombre(), jugador.getPuntaje(), jugador.getNivel(), jugador.getFecha(), jugador.getHora()))

        btnCerrar = ttk.Button(Puntajes, text="Cerrar", command=Puntajes.destroy)
        btnCerrar.pack(pady=10)

        Estilo = ttk.Style()
        Estilo.configure("Cierre.TButton", background="#3a1824", foreground="#000000", font=("Arial", 10))

        btnCerrar.configure(style="Cierre.TButton")

        Puntajes.mainloop()

    def borrar_puntajes(self, archivo):
        with open(archivo, 'w') as archivo:
            json.dump([], archivo)
        messagebox.showinfo("Puntajes Borrados", "Todos los puntajes han sido borrados.")
