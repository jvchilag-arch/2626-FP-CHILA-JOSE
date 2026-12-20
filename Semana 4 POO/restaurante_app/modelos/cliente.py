class Cliente:
    """Almacena los datos de contacto de un cliente."""

    def __init__(self, nombre: str, telefono: str) -> None:
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self) -> str:
        return f"{self.nombre} - Teléfono: {self.telefono}"
