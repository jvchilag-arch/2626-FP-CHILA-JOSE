from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    restaurante = Restaurante("La Mesa de José")

    # Creamos productos propios del menú del restaurante.
    productos = [
        Producto("Locro de papa", "Plato principal", 4.50),
        Producto("Jugo de naranjilla", "Bebida", 1.75),
        Producto("Tarta de chocolate", "Postre", 2.80),
    ]
    for producto in productos:
        restaurante.agregar_producto(producto)

    # Registramos clientes y mostramos la información administrada.
    clientes = [
        Cliente("Ana López", "0991234567"),
        Cliente("Carlos Pérez", "0987654321"),
    ]
    for cliente in clientes:
        restaurante.registrar_cliente(cliente)

    print(f"=== Sistema de {restaurante.nombre} ===")
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
