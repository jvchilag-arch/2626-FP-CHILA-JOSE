def registrar_mascota():
    """Solicita y devuelve los datos básicos de una mascota."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa. Intente nuevamente.")
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n===== Información de la mascota =====")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


def main():
    print("=== Registro tradicional de mascotas ===")
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
