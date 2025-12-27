# ARCHIVO 1: servicios.py
# Este archivo contiene la lógica de negocio. Aquí es donde definimos qué significa "agregar" o "calcular" en nuestro sistema.

# Python

# =================================================================
# MÓDULO: servicios.py
# DESCRIPCIÓN: Contiene todas las operaciones lógicas sobre la 
#              lista de diccionarios que representa el inventario.
# =================================================================

def agregar_producto(inventario, nombre, precio, cantidad):
    """
    Propósito: Crea un nuevo producto y lo guarda en la lista.
    Parámetros:
        - inventario: La lista actual de productos.
        - nombre: Texto con el nombre del producto.
        - precio: Número decimal con el costo.
        - cantidad: Número entero con las existencias.
    Retorno: Ninguno (modifica la lista por referencia).
    """
    # Se crea un 'diccionario', que es una estructura clave:valor.
    # Esto permite agrupar los datos de un solo producto en un solo lugar.
    nuevo_producto = {
        "nombre": nombre, 
        "precio": precio, 
        "cantidad": cantidad
    }
    # .append() añade este nuevo diccionario al final de nuestra lista de inventario.
    inventario.append(nuevo_producto)
    print(f"✅ ÉXITO: Se ha registrado '{nombre}' correctamente.")

def mostrar_inventario(inventario):
    """
    Propósito: Recorrer la lista y mostrar los datos de forma legible.
    """
    # Validamos si la lista tiene elementos usando len() (longitud).
    if len(inventario) == 0:
        print("⚠️ AVISO: No hay productos registrados para mostrar.")
        return

    print("\n" + "="*40)
    print("      LISTADO DE INVENTARIO COMPLETO")
    print("="*40)
    # Usamos un bucle 'for' para visitar cada producto (diccionario) de la lista.
    for p in inventario:
        # Extraemos los valores usando sus llaves correspondientes.
        print(f"📦 PRODUCTO: {p['nombre']:<15} | PRECIO: ${p['precio']:>8.2f} | STOCK: {p['cantidad']:>5}")
    print("="*40)

def buscar_producto(inventario, nombre):
    """
    Propósito: Localizar un producto específico por su nombre.
    Retorno: El diccionario del producto si existe, o None si no.
    """
    # Recorremos la lista uno por uno.
    for p in inventario:
        # Comparamos el nombre guardado con el buscado, ambos en minúsculas (.lower()).
        if p["nombre"].lower() == nombre.lower():
            return p # Si lo encuentra, devuelve el diccionario y termina la función.
    return None # Si el bucle termina y no encontró nada, devuelve "Nada".

def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """
    Propósito: Modificar datos de un producto ya existente.
    """
    # Primero usamos la función de buscar para ver si el producto existe.
    producto = buscar_producto(inventario, nombre)
    
    if producto:
        # Si el usuario envió un precio (no es None), lo actualizamos.
        if nuevo_precio is not None:
            producto["precio"] = nuevo_precio
        # Si el usuario envió una cantidad, la actualizamos.
        if nueva_cantidad is not None:
            producto["cantidad"] = nueva_cantidad
        print(f"🔄 PRODUCTO ACTUALIZADO: {nombre}")
    else:
        print("❌ ERROR: No se encontró el producto para actualizar.")

def eliminar_producto(inventario, nombre):
    """
    Propósito: Quitar un producto de la lista permanentemente.
    """
    producto = buscar_producto(inventario, nombre)
    if producto:
        # .remove() busca el objeto exacto en la lista y lo elimina.
        inventario.remove(producto)
        print(f"🗑️ ELIMINADO: El producto '{nombre}' fue borrado.")
    else:
        print("❌ ERROR: No se pudo eliminar porque no existe.")

def calcular_estadisticas(inventario):
    """
    Propósito: Procesar datos numéricos para obtener métricas clave.
    Retorno: Un diccionario con 4 métricas calculadas.
    """
    if not inventario:
        return None

    # REQUERIMIENTO TASK 3: Uso de función Lambda para calcular subtotal (Precio * Cantidad)
    # p es el diccionario que entra, y devuelve el resultado de la multiplicación.
    subtotal_lambda = (lambda p: p["precio"] * p["cantidad"])

    # Calculamos la suma de todas las cantidades usando una comprensión de lista.
    unidades_totales = sum(p["cantidad"] for p in inventario)
    
    # Calculamos el valor monetario total usando la lambda definida arriba.
    valor_total = sum(subtotal_lambda(p) for p in inventario)
    
    # max() busca el valor más alto. 'key' le dice bajo qué criterio comparar.
    producto_mas_caro = max(inventario, key=lambda x: x["precio"])
    producto_mayor_stock = max(inventario, key=lambda x: x["cantidad"])

    # Devolvemos un paquete con todos los resultados.
    return {
        "unidades": unidades_totales,
        "valor": valor_total,
        "caro": producto_mas_caro,
        "stock": producto_mayor_stock
    }