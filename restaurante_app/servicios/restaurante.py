# Clase Restaurante - Servicio principal
# Autor: Derick Daniel Borrero Leon

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto agregado: {producto.nombre}")

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        print(f"Cliente agregado: {cliente.nombre}")

    def mostrar_productos(self):
        print("\n--- MENU DEL RESTAURANTE ---")
        for p in self.productos:
            print(p)

    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for c in self.clientes:
            print(c)

    def __str__(self):
        return f"Restaurante: {self.nombre}"
