from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el catálogo de productos y los clientes registrados."""

    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.clientes.append(cliente)

    def mostrar_productos(self) -> None:
        print(f"\nProductos de {self.nombre}")
        print("-" * 40)
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self) -> None:
        print(f"\nClientes de {self.nombre}")
        print("-" * 40)
        for cliente in self.clientes:
            print(f"- {cliente}")
