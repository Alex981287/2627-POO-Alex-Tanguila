# Clase Mascota
# Programacion orientada a objetos

class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, fecha_nacimiento):
        self.nombre = nombre
        self.especie = especie
        self.fecha_nacimiento = fecha_nacimiento

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Fecha de nacimiento:", self.fecha_nacimiento)

    # Metodo para mostrar el sonido
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: Guau guau")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: Miau miau")
        else:
            print(self.nombre, "hace un sonido de animal")
