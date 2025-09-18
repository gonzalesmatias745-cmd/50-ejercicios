class Inventario:
    def __init__(self):
        self.items = {}
    def agregar(self, producto, cantidad):
        self.items[producto] = cantidad
    def total(self):
        return sum(self.items.values())

inv = Inventario()
inv.agregar("Item2", 10)
inv.agregar("Item3", 4)
print(inv.total())
