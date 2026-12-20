class Producto:
    """Representa un plato o bebida disponible en el restaurante."""

    def __init__(self, nombre: str, categoria: str, precio: float) -> None:
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self) -> str:
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
