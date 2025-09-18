class Inventario:
    def __init__(self):
        self.items = {}
    def agregar(self, producto, cantidad):
        self.items[producto] = cantidad
    def total(self):
        return sum(self.items.values())

inv = Inventario()
inv.agregar("Item5", 25)
inv.agregar("Item6", 10)
print(inv.total())
