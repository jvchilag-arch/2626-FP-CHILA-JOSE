from mascota import Mascota


def main():
    """Crea objetos Mascota y ejecuta sus métodos."""
    mascota1 = Mascota("Luna", "Perro", 4)
    mascota2 = Mascota("Milo", "Gato", 2)

    mascotas = [mascota1, mascota2]

    print("=== Registro orientado a objetos ===")
    for mascota in mascotas:
        mascota.mostrar_informacion()
        print(f"Sonido: {mascota.hacer_sonido()}")


if __name__ == "__main__":
    main()
