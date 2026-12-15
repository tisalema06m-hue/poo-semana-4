# Archivo principal - Sistema de Restaurante
# Autor: Derick Daniel Borrero Leon

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    print("=== SISTEMA DE RESTAURANTE ===")

    # Crear restaurante
    mi_restaurante = Restaurante("El Sabor de Derick")
    print(mi_restaurante)

    # Crear productos
    p1 = Producto("Encebollado", 3.50, "Plato")
    p2 = Producto("Jugo de Naranja", 1.50, "Bebida")
    p3 = Producto("Ceviche", 5.00, "Plato")

    # Crear clientes
    c1 = Cliente("Maria Lopez", "0987654321")
    c2 = Cliente("Juan Perez", "0991234567")

    # Agregar al restaurante
    mi_restaurante.agregar_producto(p1)
    mi_restaurante.agregar_producto(p2)
    mi_restaurante.agregar_producto(p3)

    mi_restaurante.agregar_cliente(c1)
    mi_restaurante.agregar_cliente(c2)

    # Mostrar todo
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()
