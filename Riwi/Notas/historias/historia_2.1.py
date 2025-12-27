# inventario = []

# while True:
#     try:
#         print("\n--- MENÚ PRINCIPAL ---")
#         print("1. Agregar producto")
#         print("2. Mostrar inventario")
#         print("3. Calcular estadísticas")
#         print("4. Salir")
        
#         opcion = int(input("Ingrese un número para elegir la acción: "))

#         if opcion == 1:
#             while True:    
#                 print("\n--- Agregando Producto ---")
#                 name = input("Ingrese el nombre del producto: ")
                
#                 # Validación de Precio
#                 while True:
#                     try:
#                         price = float(input("Ingrese el precio: "))
#                         break
#                     except ValueError:
#                         print("Error: Debe ingresar un valor numérico.")
                        
#                 # Validación de Cantidad
#                 while True:
#                     try:
#                         cantidad = int(input("Ingrese la cantidad: "))
#                         break
#                     except ValueError:
#                         print("Error: Debe ingresar un número entero.")
                                            
#                 # Guardar en inventario
#                 producto = {"nombre": name, "precio": price, "cantidad": cantidad}
#                 inventario.append(producto)
#                 print(f"¡{name} agregado con éxito!")
                
#                 # Pregunta para continuar o salir al menú
#                 repetir = input("¿Quieres agregar otro producto? (si/no): ").lower()
#                 if repetir == 'no':
#                     break # Rompe el bucle de agregar y vuelve al menú principal
                
#         elif opcion == 2:
#             print("\n--- Inventario Actual ---")
#             for p in inventario:
#                 print(p)
                
            
#         elif opcion == 3:
#             print("\n--- Estadísticas ---")
#             # Aquí iría tu lógica de cálculos
            
#         elif opcion == 4:
#             print("Saliendo del sistema...")
#             break # Rompe el bucle principal y termina el programa
            
#         else:
#             print("Opción inválida. Intente de nuevo.")

#     except ValueError:
#         print("Error: Por favor, ingrese un número válido del 1 al 4.")

    # dic = {"a": 1, "b": 2, "c": 3}
    # for clave, valor in dic.items():
    #     print(clave, valor)