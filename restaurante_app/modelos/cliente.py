# Clase Cliente - Restaurante
# Autor: Derick Daniel Borrero Leon

class Cliente:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        return f"Cliente: {self.nombre} - Tel: {self.telefono}"

    def mostrar_info(self):
        print(f"Cliente: {self.nombre} | Telefono: {self.telefono}")
