
class Mascota:

#Creacion de la clase Mascota con sus atributos y métodos
    def __init__(self, nombre, especie, sexo, edad):
        self.nombre = nombre
        self.especie = especie
        self.sexo = sexo    
        self.edad = edad

#Método para mostrar la información de la mascota
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Sexo   : {self.sexo}")
        print(f"Edad   : {self.edad}")

#Método para registrar la mascota
    def registro(self):
        print(f"¡Felicitaciones! Su mascota '{self.nombre}' ha sido registrada.")