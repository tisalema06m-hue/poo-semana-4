# Clase Producto - Restaurante
# Autor: Derick Daniel Borrero Leon

class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self):
        return f"{self.nombre} - ${self.precio} ({self.categoria})"

    def mostrar_info(self):
        print(f"Producto: {self.nombre} | Precio: ${self.precio} | Categoria: {self.categoria}")
