nombre = "archivo_3.txt"
with open(nombre, "w", encoding="utf-8") as f:
    for j in range(3):
        f.write(f"Linea {j}\n")
with open(nombre, "r", encoding="utf-8") as f:
    print(f.read())
