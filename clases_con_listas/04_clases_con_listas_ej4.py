class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []
    def agregar_nota(self, nota):
        self.notas.append(nota)
    def promedio(self):
        return sum(self.notas)/len(self.notas) if self.notas else 0

e = Estudiante("Alumno4")
e.agregar_nota(6)
e.agregar_nota(7)
print(e.nombre, e.promedio())
