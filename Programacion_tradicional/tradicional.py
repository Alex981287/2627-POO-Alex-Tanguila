# Programa de gestion de mascotas
# Programacion tradicional

# Funcion para registrar una mascota
def registrar_mascota(numero):
    print("\nREGISTRO DE LA MASCOTA", numero)

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    fecha_nacimiento = input("Ingrese la fecha de nacimiento: ")

    return nombre, especie, fecha_nacimiento


# Funcion para mostrar la informacion
def mostrar_informacion(nombre, especie, fecha_nacimiento):
    print("\n--- INFORMACION DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Fecha de nacimiento:", fecha_nacimiento)


# Funcion principal
def main():
    print("SISTEMA DE GESTION DE MASCOTAS")

    mascota1 = registrar_mascota(1)
    mascota2 = registrar_mascota(2)

    mostrar_informacion(mascota1[0], mascota1[1], mascota1[2])
    mostrar_informacion(mascota2[0], mascota2[1], mascota2[2])


# Ejecutar el programa
main()
