class Inventario:
    def __init__(self):
        self.items = {}
    def agregar(self, producto, cantidad):
        self.items[producto] = cantidad
    def total(self):
        return sum(self.items.values())

inv = Inventario()
inv.agregar("Item1", 5)
inv.agregar("Item2", 2)
print(inv.total())
