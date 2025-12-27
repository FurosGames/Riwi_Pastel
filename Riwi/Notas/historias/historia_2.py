# 1. Validación de datos con condicionales:
# Crea un menú que pregunte al usuario qué acción desea realizar:
# Agregar producto
# Mostrar inventario
# Calcular estadísticas
# Salir
# Usa condicionales if, elif y else para procesar la opción elegida.
# Si el usuario ingresa una opción inválida, muestra un mensaje de error y pide nuevamente la entrada.

# 2. Implementar un bucle para múltiples registros:
# Envuelve el menú en un bucle while que continúe ejecutándose hasta que el usuario elija salir.
# Permite agregar varios productos seguidos (nombre, precio y cantidad).
# Cada producto debe almacenarse como un diccionario dentro de una lista llamada inventario.
# producto = {"nombre": "Lápiz", "precio": 500, "cantidad": 3}
# inventario.append(producto)

# 3. Mostrar todos los productos del inventario:
# Implementa una opción en el menú que recorra el inventario con un bucle for.
# Muestra todos los productos en un formato claro:
# Producto: Lápiz | Precio: 500 | Cantidad: 3
# Si el inventario está vacío, muestra un mensaje que lo indique.

# Implementa en el menú una opción para calcular:
# El valor total del inventario (sumatoria de precio × cantidad).
# La cantidad total de productos registrados.
# Muestra los resultados usando print() de manera clara.
inventario = []

while True:
    try:
        # Impresion en pantantalla
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Calcular estadísticas")
        print("4. Salir")
        
        # variable para cada opcion
        opcion = int(input("Ingrese un número para elegir la acción: "))
        
        if opcion == 1:
            while True:    
                print("\n--- Agregando Producto ---")
                name = input("Ingrese el nombre del producto: ")
                
                # Ingrese el precio tipo float decimal
                while True:
                    try:
                        price = float(input("Ingrese el valor, debe ser un tipo de dato numérico: "))
                        break
                    except ValueError:
                        print("Ingrese el tipo de dato correcto, debe ser numerico 1: ")
                        
                # Ingrese la cantidad tipo entero
                while True:
                    try:
                        cantidad = int(input("Ingrese la cantidad que lleva del producto, debe ser un número entero: "))
                        break
                    except ValueError:
                        print("Ingrese el tipo de dato correcto 2: ")
                                            
                # Creacion de la lista
                crear_producto = {"nombre": name, "precio": price, "cantidad": cantidad}
                
                # Creacion del producto
                inventario.append(crear_producto)
                print(inventario)
                
                repetir_producto = input("¿Quieres agregar otro producto si/no?").lower()                
                if repetir_producto == 'si':
                    continue
                elif repetir_producto == 'no':
                    break
                
        elif opcion == 2:
            print("2. Mostrar inventario")
            
        # verificamos que la lista no este vacia
            if len(inventario) == 0:
                print("El inventario está vacío.")
            
            else:
                print("--- Lista de Productos ---")
                for producto in inventario:
                    print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")
            
        elif opcion == 3:
            print("3. Calcular estadísticas")
            if len(inventario) == 0:
                print("No hay datos para calcular.")
            else:
                print("Estamos dentro")
                cantidad_total = 0
                valor_total = 0
                for producto in inventario:
                    cantidad_total += producto['cantidad']
                    valor_total += producto['cantidad'] * producto['precio'] 
                print(f"el total de la compra es {valor_total}, la cantidad total de unidades de productos son {cantidad_total}")
             
        elif opcion == 4:
            print("4. Salir")
            break
        
        # condicionales segun la respuesta guardada en la variable opcion
        else:
            print("La opción no es válida, intentelo de nuevo")
        
    except ValueError:
        print("ingrese solo valores numéricos, las opciones son: 1 2 3 4")