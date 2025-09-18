class Punto:
    def __init__(self, x, y):
        self.coord = (x, y)
    def mover(self, dx, dy):
        self.coord = (self.coord[0]+dx, self.coord[1]+dy)
    def mostrar(self):
        return self.coord

p = Punto(5, 10)
p.mover(5, 6)
print(p.mostrar())
