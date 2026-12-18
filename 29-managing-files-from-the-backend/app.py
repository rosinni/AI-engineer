import os

path = "data/users.csv"
absolute_path = os.path.abspath(path)
print("Ruta absoluta del archivo:", absolute_path)
if os.path.exists(path):
    with open(path, "r", encoding="utf-8") as f:
        data = f.read()
        print(data)
else:
    print(f"Archivo no encontrado: {path}")
