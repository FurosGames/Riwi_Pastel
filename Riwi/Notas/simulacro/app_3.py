# Este es el archivo que tú ejecutas. Une a los otros dos.
# IMPORTAMOS las funciones de los otros archivos
from servicios_1 import *
from archivos_2 import *

def menu():
    inventario = [] # Nuestra base de datos en memoria
    
    while True:
        print("\n--- MENÚ INVENTARIO ---")
        print("1. Agregar | 2. Mostrar | 3. Estadísticas | 4. Guardar | 5. Cargar | 9. Salir")
        op = input("Opción: ")
        
        if op == "1":
            # Captura de datos básica
            n = input("Nombre: ")
            p = float(input("Precio: "))
            c = int(input("Cantidad: "))
            agregar_producto(inventario, n, p, c)
            
        elif op == "3":
            e = calcular_estadisticas(inventario)
            if e:
                print(f"Total $: {e['v_total']} | Más caro: {e['p_caro']['nombre']}")
                
        elif op == "4":
            ruta = input("Nombre del archivo (ej: datos.csv): ")
            guardar_csv(inventario, ruta)
            
        elif op == "5":
            ruta = input("Ruta del archivo: ")
            nuevos, err = cargar_csv(ruta)
            if nuevos is not None:
                conf = input("¿Sobrescribir? (S/N): ").upper()
                if conf == 'S':
                    inventario.clear()
                    inventario.extend(nuevos)
                else:
                    # Fusión simple: se añaden los nuevos al final
                    inventario.extend(nuevos)
                print(f"Carga lista. Filas ignoradas por error: {err}")
                
        elif op == "9":
            break

if __name__ == "__main__":
    menu()