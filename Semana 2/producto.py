class Producto:
    """Representa un producto disponible en una tienda."""

    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def vender(self, cantidad_vendida):
        """Reduce la cantidad disponible si hay suficiente stock."""
        if cantidad_vendida <= 0:
            print("La cantidad vendida debe ser mayor que cero.")
        elif cantidad_vendida > self.cantidad:
            print("No hay suficiente stock de", self.nombre)
        else:
            self.cantidad -= cantidad_vendida
            print("Venta realizada. Stock restante:", self.cantidad)

    def mostrar_informacion(self):
        """Muestra los datos principales del producto."""
        print("Producto:", self.nombre)
        print("Precio: $", self.precio)
        print("Cantidad disponible:", self.cantidad)
        print()


# Creación de dos objetos diferentes
producto1 = Producto("Laptop", 850.0, 10)
producto2 = Producto("Mouse", 25.0, 30)

producto1.mostrar_informacion()
producto2.mostrar_informacion()

producto1.vender(3)
producto2.vender(35)
