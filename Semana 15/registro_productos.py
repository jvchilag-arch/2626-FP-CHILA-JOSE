def agregar_producto(inventario, nombre, precio, cantidad):
    """Agrega un producto al inventario (diccionario). Si existe, actualiza cantidad y precio."""
    if nombre in inventario:
        inventario[nombre]['cantidad'] += cantidad
        inventario[nombre]['precio'] = precio
    else:
        inventario[nombre] = {'precio': precio, 'cantidad': cantidad}
    return inventario


def eliminar_producto(inventario, nombre):
    """Elimina un producto del inventario. Retorna True si se eliminó, False si no existía."""
    return inventario.pop(nombre, None) is not None


def buscar_producto(inventario, nombre):
    """Retorna la información del producto o None si no existe."""
    return inventario.get(nombre)


def mostrar_productos(inventario):
    """Imprime el inventario de forma ordenada."""
    if not inventario:
        print("El inventario está vacío.")
        return
    print("Inventario de productos:")
    for nombre, info in inventario.items():
        print(f"- {nombre}: Precio=${info['precio']}, Cantidad={info['cantidad']}")


if __name__ == "__main__":
    # Inventario inicial vacío (diccionario)
    inventario = {}

    # Agregar productos
    agregar_producto(inventario, 'Manzanas', 0.5, 30)
    agregar_producto(inventario, 'Leche', 1.2, 10)
    agregar_producto(inventario, 'Pan', 0.8, 20)

    # Mostrar inventario
    mostrar_productos(inventario)

    # Buscar un producto
    producto = buscar_producto(inventario, 'Leche')
    print("\nBúsqueda: Leche ->", producto)

    # Eliminar un producto
    eliminado = eliminar_producto(inventario, 'Pan')
    print(f"\nPan eliminado: {eliminado}")

    # Mostrar inventario final
    print() 
    mostrar_productos(inventario)
