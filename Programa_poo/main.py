# Programa principal para crear y mostrar información de mascotas utilizando la clase Mascota
from mascota import Mascota

# Creación de objetos de la clase Mascota
mascota1 = Mascota(
    "Athena",
    "Perro",
    "Hembra",
    "2"
)
mascota2 = Mascota(
    "Simba",
    "Gato",
    "Macho",
    "1.5"
)

# Mostrar la información de cada mascota y registrar su información
mascota1.mostrar_informacion()
mascota1.registro()

print()

mascota2.mostrar_informacion()
mascota2.registro()
