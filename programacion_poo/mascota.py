class Mascota:
    """Representa una mascota y encapsula su información básica."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos almacenados en el objeto."""
        print("\n===== Información de la mascota =====")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Devuelve un sonido según la especie registrada."""
        especie = self.especie.lower()
        sonidos = {
            "perro": "Guau, guau",
            "gato": "Miau",
            "ave": "Pío, pío",
            "conejo": "Roarr",
        }
        return sonidos.get(especie, "La mascota hace un sonido")
