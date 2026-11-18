from inventory import Inventario
from exceptions import ErrorInventario


def main():
    inventario = Inventario()
    print("Bienvenido al sistema de inventario.")
    while True:
        codigo = input("Ingrese el código del producto (o 'salir' para terminar): ").strip().upper()
        if codigo == "SALIR":
            print("Saliendo del sistema de inventario.")
            break
        cantidad_str = input("Ingrese la cantidad a retirar: ")
        try:
            cantidad = int(cantidad_str)
            inventario.retirar(codigo, cantidad)
        except ValueError:
            print("Error: La cantidad debe ser un número entero.")
        except ErrorInventario as e:
            print(f"Error de inventario: {e}")
        else:
            producto = inventario.productos[codigo]
            print(f"Operación exitosa. Stock restante del producto {codigo}: {producto.stock}")


if __name__ == "__main__":
    main()