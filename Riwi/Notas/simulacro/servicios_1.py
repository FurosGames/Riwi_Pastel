# MODULO DE SERVICIOS: Contiene la lógica del inventario

def agregar_producto(inventario, nombre, precio, cantidad):
    """
    Crea un diccionario y lo añade a la lista 'inventario'.
    Parametros: lista, string, float, int.
    """
    # Creamos la estructura de diccionario exigida
    nuevo = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    inventario.append(nuevo)
    print(f"-> {nombre} añadido.")

def mostrar_inventario(inventario):
    """Recorre la lista y muestra cada diccionario con formato."""
    if not inventario:
        print("Inventario vacío.")
    else:
        for p in inventario:
            print(f"Producto: {p['nombre']} | $: {p['precio']} | Stock: {p['cantidad']}")

def buscar_producto(inventario, nombre):
    """Busca por nombre (sin importar mayúsculas) y retorna el objeto."""
    for p in inventario:
        if p["nombre"].lower() == nombre.lower():
            return p
    return None

def calcular_estadisticas(inventario):
    """
    Calcula totales y busca máximos.
    Retorna un diccionario con los resultados.
    """
    if not inventario: return None
    
    # Lambda para subtotal (Exigencia Task 3)
    subtotal = (lambda p: p["precio"] * p["cantidad"])
    
    unidades = sum(p["cantidad"] for p in inventario)
    valor_t = sum(subtotal(p) for p in inventario)
    # Buscamos el objeto con el precio/cantidad más alta
    caro = max(inventario, key=lambda x: x["precio"])
    stock = max(inventario, key=lambda x: x["cantidad"])
    
    return {
        "u_totales": unidades,
        "v_total": valor_t,
        "p_caro": caro,
        "p_stock": stock
    }