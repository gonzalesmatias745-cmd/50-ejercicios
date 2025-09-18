nombre = "archivo_2.txt"
with open(nombre, "w", encoding="utf-8") as f:
    for j in range(2):
        f.write(f"Linea {j}\n")
with open(nombre, "r", encoding="utf-8") as f:
    print(f.read())
