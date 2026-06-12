
# Programa tradicional para registrar y mostrar información de una mascota
def registrar_Mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    sexo = input("Ingrese el sexo Hembra o Macho: ")
    edad = input("Ingrese la edad: ")
    return nombre, especie, sexo, edad

# Función para mostrar la información de la mascota
def mostrar_Mascota(nombre, especie, sexo, edad):
    print("\n===== INFORMACIÓN DE SU MASCOTA =====")
    print(f"nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Sexo   : {sexo}")
    print(f"Edad   : {edad}")

# Programa principal
nombre, especie, sexo, edad = registrar_Mascota()
mostrar_Mascota(nombre, especie, sexo, edad)