# ARCHIVO 3: app.py
# Este es el centro de mando que el usuario final interactúa.
# =================================================================
# ARCHIVO PRINCIPAL: app.py
# DESCRIPCIÓN: Interfaz de usuario por consola. Coordina las 
#              funciones de lógica y persistencia.
# =================================================================

# Importamos todas las herramientas que creamos en los otros archivos.
from servicios import *
from archivos import guardar_csv, cargar_csv

def sistema_principal():
    # Esta lista vive en la memoria RAM mientras el programa esté abierto.
    inventario_memoria = []
    
    # Bucle infinito para que el programa no se cierre tras una sola acción.
    while True:
        print("\n--- 🛒 GESTIÓN DE INVENTARIO PROFESIONAL ---")
        print("1. Agregar Producto     2. Mostrar Inventario   3. Buscar Producto")
        print("4. Actualizar Producto  5. Eliminar Producto    6. Ver Estadísticas")
        print("7. Guardar en CSV       8. Cargar desde CSV     9. Salir del Sistema")
        
        opcion = input("\n👉 Selecciona una opción (1-9): ")

        # try/except general para capturar cualquier error de entrada del usuario.
        try:
            if opcion == "1":
                nom = input("Nombre del producto: ")
                pre = float(input("Precio unitario: "))
                can = int(input("Cantidad inicial: "))
                if pre < 0 or can < 0:
                    print("❌ Error: Precio o cantidad no pueden ser negativos.")
                else:
                    agregar_producto(inventario_memoria, nom, pre, can)

            elif opcion == "2":
                mostrar_inventario(inventario_memoria)

            elif opcion == "3":
                nom = input("Nombre a buscar: ")
                encontrado = buscar_producto(inventario_memoria, nom)
                if encontrado:
                    print(f"✅ Resultado: {encontrado}")
                else:
                    print("❌ Producto no localizado.")

            elif opcion == "4":
                nom = input("Nombre del producto a modificar: ")
                p_str = input("Nuevo precio (deja vacío para no cambiar): ")
                c_str = input("Nueva cantidad (deja vacío para no cambiar): ")
                
                # Convertimos solo si el usuario escribió algo.
                p = float(p_str) if p_str else None
                c = int(c_str) if c_str else None
                actualizar_producto(inventario_memoria, nom, p, c)

            elif opcion == "5":
                nom = input("Nombre del producto a borrar: ")
                eliminar_producto(inventario_memoria, nom)

            elif opcion == "6":
                stats = calcular_estadisticas(inventario_memoria)
                if stats:
                    print("\n--- 📊 REPORTE DE ESTADÍSTICAS ---")
                    print(f"Total unidades en stock: {stats['unidades']}")
                    print(f"Inversión total:         ${stats['valor']:.2f}")
                    print(f"Producto más costoso:    {stats['caro']['nombre']} (${stats['caro']['precio']})")
                    print(f"Mayor disponibilidad:    {stats['stock']['nombre']} ({stats['stock']['cantidad']} uds)")
                else:
                    print("⚠️ No hay datos suficientes para generar estadísticas.")

            elif opcion == "7":
                ruta = input("Escribe el nombre del archivo para guardar (ej: datos.csv): ")
                guardar_csv(inventario_memoria, ruta)

            elif opcion == "8":
                ruta = input("Escribe el nombre del archivo a cargar: ")
                datos_nuevos, num_errores = cargar_csv(ruta)
                
                if datos_nuevos is not None:
                    # TASK 5: Decidir política de carga.
                    pregunta = input("¿Deseas SOBRESCRIBIR el inventario actual? (S para Sí / N para Fusionar): ").upper()
                    
                    if pregunta == "S":
                        # Reemplazamos el contenido de la lista original.
                        inventario_memoria[:] = datos_nuevos
                        print("♻️ Inventario reemplazado por completo.")
                    else:
                        # FUSIÓN: Si existe se suma cantidad y actualiza precio, si no se agrega.
                        for d in datos_nuevos:
                            # Buscamos si el nombre ya existe en la memoria.
                            existente = buscar_producto(inventario_memoria, d["nombre"])
                            if existente:
                                existente["cantidad"] += d["cantidad"] # Sumamos stock
                                existente["precio"] = d["precio"]      # Actualizamos al precio más reciente
                            else:
                                inventario_memoria.append(d) # Lo agregamos como nuevo
                        print("🤝 Inventario fusionado con el archivo.")
                    
                    print(f"📢 Resumen: {len(datos_nuevos)} filas procesadas. {num_errores} errores omitidos.")

            elif opcion == "9":
                print("👋 Cerrando sistema. ¡Hasta pronto!")
                break # Rompe el bucle while y termina el programa.

            else:
                print("⚠️ Opción no válida. Intenta con números del 1 al 9.")

        except ValueError:
            # Este bloque se ejecuta si el usuario mete letras donde van números.
            print("❌ ERROR: Entrada inválida. Asegúrate de usar números para precio y cantidad.")
        except Exception as e:
            # Captura cualquier otro error para que la app no se cuelgue.
            print(f"❌ OCURRIÓ UN PROBLEMA: {e}")

# Este condicional asegura que el código solo corra si ejecutas este archivo directamente.
if __name__ == "__main__":
    sistema_principal()