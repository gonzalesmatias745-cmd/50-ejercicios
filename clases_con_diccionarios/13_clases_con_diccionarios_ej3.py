class Inventario:
    def __init__(self):
        self.items = {}
    def agregar(self, producto, cantidad):
        self.items[producto] = cantidad
    def total(self):
        return sum(self.items.values())

inv = Inventario()
inv.agregar("Item3", 15)
inv.agregar("Item4", 6)
print(inv.total())
