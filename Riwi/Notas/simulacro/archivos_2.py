# Este archivo se encarga de hablar con el disco duro (CSV).
import csv

def guardar_csv(inventario, ruta):
    """Guarda la lista en un CSV. Valida que no esté vacío."""
    if not inventario:
        print("Error: Inventario vacío, nada que guardar.")
        return
    try:
        with open(ruta, 'w', newline='', encoding='utf-8') as f:
            # Definimos las cabeceras obligatorias
            escritor = csv.DictWriter(f, fieldnames=["nombre", "precio", "cantidad"])
            escritor.writeheader()
            escritor.writerows(inventario)
        print(f"Inventario guardado en: {ruta}")
    except Exception as e:
        print(f"Error de permisos o escritura: {e}")

def cargar_csv(ruta):
    """Lee el CSV, valida filas y retorna lista + conteo de errores."""
    productos = []
    errores = 0
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            lector = csv.DictReader(f)
            for fila in lector:
                try:
                    # Validar tipos y valores no negativos
                    p = float(fila['precio'])
                    c = int(fila['cantidad'])
                    if p < 0 or c < 0: raise ValueError
                    productos.append({"nombre": fila['nombre'], "precio": p, "cantidad": c})
                except:
                    errores += 1
        return productos, errores
    except FileNotFoundError:
        print("Archivo no encontrado.")
        return None, 0