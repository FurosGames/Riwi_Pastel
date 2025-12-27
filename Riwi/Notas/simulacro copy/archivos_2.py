# ARCHIVO 2: archivos.py
# Este archivo es el puente entre el programa y el disco duro.


# =================================================================
# MÓDULO: archivos.py
# DESCRIPCIÓN: Maneja la lectura y escritura de archivos CSV
#              asegurando que los datos persistan al cerrar el programa.
# =================================================================

import csv # Librería estándar para manejar archivos separados por comas.

def guardar_csv(inventario, ruta):
    """
    Propósito: Escribir el contenido de la lista en un archivo físico.
    """
    # TASK 4: Validar si el inventario está vacío antes de intentar guardar.
    if not inventario:
        print("⚠️ ABORTADO: El inventario está vacío. No hay nada que guardar.")
        return

    # try/except: Atrapa errores (como falta de permisos) para que el programa no "explote".
    try:
        # Abrimos el archivo en modo escritura ('w' de write). 
        # encoding='utf-8' es para que acepte tildes y caracteres especiales.
        with open(ruta, mode='w', newline='', encoding='utf-8') as f:
            # Definimos los nombres de las columnas (el encabezado).
            campos = ["nombre", "precio", "cantidad"]
            escritor = csv.DictWriter(f, fieldnames=campos)
            
            # Escribimos la primera fila (encabezado).
            escritor.writeheader()
            # Escribimos todos los diccionarios de la lista automáticamente.
            escritor.writerows(inventario)
            
        print(f"💾 ARCHIVO GUARDADO: Los datos están seguros en '{ruta}'.")
    except PermissionError:
        print("❌ ERROR DE PERMISOS: No se puede escribir en esa ubicación.")
    except Exception as e:
        print(f"❌ ERROR INESPERADO AL GUARDAR: {e}")

def cargar_csv(ruta):
    """
    Propósito: Leer un archivo CSV y convertirlo en lista de diccionarios.
    Retorno: Tupla (lista_de_productos, numero_de_errores).
    """
    datos_leidos = []
    contador_errores = 0
    
    try:
        with open(ruta, mode='r', encoding='utf-8') as f:
            # DictReader usa la primera fila del CSV como llaves del diccionario.
            lector = csv.DictReader(f)
            
            # TASK 5: Validar que el archivo tenga las columnas correctas.
            if lector.fieldnames != ["nombre", "precio", "cantidad"]:
                print("❌ FORMATO INVÁLIDO: Las columnas del CSV no son las correctas.")
                return None, 0

            # Iteramos fila por fila del archivo.
            for fila in lector:
                try:
                    # Convertimos los textos del CSV a números reales.
                    nombre = fila["nombre"]
                    precio = float(fila["precio"])
                    cantidad = int(fila["cantidad"])
                    
                    # Validamos que no sean negativos.
                    if precio < 0 or cantidad < 0:
                        raise ValueError("Números negativos detectados")
                    
                    # Si todo está bien, lo añadimos a la lista temporal de carga.
                    datos_leidos.append({
                        "nombre": nombre, "precio": precio, "cantidad": cantidad
                    })
                except:
                    # Si falla la conversión (ej: hay letras donde debe haber números), contamos el error.
                    contador_errores += 1
        
        return datos_leidos, contador_errores

    except FileNotFoundError:
        print("❌ ARCHIVO NO ENCONTRADO: Verifica que el nombre sea correcto.")
    except UnicodeDecodeError:
        print("❌ ERROR DE CODIFICACIÓN: El archivo no es un texto CSV válido.")
    except Exception as e:
        print(f"❌ ERROR AL CARGAR: {e}")
    
    return None, 0