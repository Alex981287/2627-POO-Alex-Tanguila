# Programa principal
# Gestion de mascotas utilizando POO

from mascota import Mascota

print("SISTEMA DE GESTION DE MASCOTAS")

# Registrar la primera mascota
print("\nREGISTRO DE LA MASCOTA 1")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
fecha1 = input("Ingrese la fecha de nacimiento: ")

# Crear el primer objeto
mascota1 = Mascota(nombre1, especie1, fecha1)

# Registrar la segunda mascota
print("\nREGISTRO DE LA MASCOTA 2")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
fecha2 = input("Ingrese la fecha de nacimiento: ")

# Crear el segundo objeto
mascota2 = Mascota(nombre2, especie2, fecha2)

# Mostrar informacion y sonidos
print("\nINFORMACION DE LAS MASCOTAS")

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
