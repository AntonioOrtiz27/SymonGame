import re

class Jugador:
    __nombre: str
    __puntaje: int
    __nivel: str
    __fecha: str
    __hora: str

    def __init__(self,nom,punt, nivel, fecha, hora):
        self.__nombre= nom
        self.__puntaje= int(punt)
        self.__nivel= nivel
        self.__fecha= fecha
        self.__hora= hora
        
    def getNombre(self):
        return self.__nombre
    
    def getPuntaje(self):
        return self.__puntaje
    
    def getNivel(self):
        return self.__nivel
    
    def getFecha(self):
        return self.__fecha
    
    def getHora(self):
         return self.__hora
    
    def __gt__(self, other):
        return self.__puntaje > other.__puntaje


    

    
