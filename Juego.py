import random
import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime

class Juego:
    def __init__(self, root, nombre, nivel):
        self.__ventana = root
        self.__jugador = nombre
        self.__nivel = nivel
        self.__puntaje = 0
        self.__secuencia = []
        self.__secuenciaJugador = []
        self.__timer = 10  # Inicializamos el temporizador en 10 segundos para niveles experto y super experto
        self.__timer_running = False  # Variable para controlar si el temporizador está corriendo
        self.crearWidgets()
        self.iniciarJuego()

    def crearWidgets(self):
        self.nombre = tk.Label(self.__ventana, text=f"Jugador: {self.__jugador}", font=("Arial", 14))
        self.nombre.pack()

        self.puntuacion = tk.Label(self.__ventana, text="Puntaje: 0", font=("Arial", 14))
        self.puntuacion.pack()

        self.botones_frame = tk.Frame(self.__ventana)
        self.botones_frame.pack()
        self.botones = []

        self.colores = ['#00ff00', '#ff0000', '#ffff00', '#0000ff']
        for color in self.colores:
            canvas = tk.Canvas(self.botones_frame, bg=color, width=100, height=150)
            canvas.grid(row=self.colores.index(color) // 2, column=self.colores.index(color) % 2, padx=2, pady=2)
            canvas.bind("<Button-1>", lambda event, col=color: self.verificar_secuencia(col))
            self.botones.append(canvas)
        
        if self.__nivel != 'Principiante':
            self.timer_label = tk.Label(self.__ventana, text=f"Tiempo restante: {self.__timer}", font=("Arial", 14))
            self.timer_label.pack()

    def iniciarJuego(self):
        self.__secuencia = []
        self.__puntaje = 0
        self.__secuenciaJugador = []
        self.generarSecuencia()
        self.mostrarSecuencia()

    def generarSecuencia(self):
        if self.__nivel == 'Super Experto':
            self.__secuencia.extend(random.choices(self.colores, k=2))
        else:
            self.__secuencia.append(random.choice(self.colores))
    
    def mostrarSecuencia(self):
        if self.__nivel == 'Principiante':
            for i, color in enumerate(self.__secuencia):
                self.__ventana.after(1000 * (i + 1), self.destellarBoton, color)
        else:
            self.__timer_running = False
            delay = 500 if self.__nivel == 'Experto' else 400  # Ajuste de velocidad para experto y super experto
            for i, color in enumerate(self.__secuencia):
                self.__ventana.after(delay * (i + 1), self.destellarBoton, color)
            self.__timer = 10
            self.__ventana.after((delay * len(self.__secuencia)) + 500, self.iniciar_timer_despues_secuencia)
        
    def iniciar_timer_despues_secuencia(self):
        self.__timer = 10
        self.__timer_running = True
        self.actualizar_timer()
        
    def destellarBoton(self, color):
        indice = self.colores.index(color)
        canvas = self.botones[indice]
        canvas.config(bg="white")
        self.__ventana.after(300, lambda: canvas.config(bg=color))

    def verificar_secuencia(self, color):
        self.__secuenciaJugador.append(color)
        if self.__secuenciaJugador == self.__secuencia[:len(self.__secuenciaJugador)]:
            if len(self.__secuenciaJugador) == len(self.__secuencia):
                self.__puntaje += 1
                self.puntuacion.config(text=f"Puntaje: {self.__puntaje}")
                self.__secuenciaJugador = []
                self.detener_timer()  # Detener el temporizador cuando se verifica la secuencia correcta
                self.generarSecuencia()
                self.__ventana.after(1000, self.mostrarSecuencia)
        else:
            self.gameOver()

    def gameOver(self):
        self.detener_timer()  # Detener el temporizador en caso de game over
        try:
            with open("simondice.json", "r") as archivo:
                puntajes = json.load(archivo)
        except FileNotFoundError:
            puntajes = []
        except json.JSONDecodeError:
            puntajes = []

        nuevo_puntaje = {
            "jugador": self.__jugador,
            "nivel": self.__nivel,
            "fecha": datetime.now().strftime("%Y-%m-%d"),
            "hora": datetime.now().strftime("%H:%M:%S"),
            "puntuacion": self.__puntaje
        }
        puntajes.append(nuevo_puntaje)

        with open("simondice.json", "w") as archivo:
            json.dump(puntajes, archivo, indent=4)

        messagebox.showinfo("Game Over", f"Game Over\nPuntuacion: {self.__puntaje}\n\nClick en Aceptar para jugar de nuevo!!")
        self.__puntaje = 0
        self.iniciarJuego()

    def actualizar_timer(self):
        if self.__timer > 0 and self.__timer_running and self.__nivel != 'Principiante':
            self.__timer -= 1
            self.timer_label.config(text=f"Tiempo restante: {self.__timer}")
            self.__ventana.after(1000, self.actualizar_timer)
        elif self.__timer == 0 and self.__nivel != 'Principiante':
            self.gameOver()

    def iniciar_timer(self):
        self.__timer_running = True
        self.actualizar_timer()

    def detener_timer(self):
        self.__timer_running = False  # Detener el temporizador










