class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []
    def agregar_nota(self, nota):
        self.notas.append(nota)
    def promedio(self):
        return sum(self.notas)/len(self.notas) if self.notas else 0

e = Estudiante("Alumno5")
e.agregar_nota(7)
e.agregar_nota(8)
print(e.nombre, e.promedio())
