# espacios.py
# Maneja todo lo relacionado con aulas, laboratorios y salas

import csv
from datetime import datetime

def registrar_espacio():
    """
    Registra un nuevo espacio académico en espacios.csv
    """

    espacio_id = input("ID del espacio: ")
    nombre = input("Nombre del espacio: ")
    tipo = input("Tipo (AULA / LABORATORIO / SALA_ESPECIAL): ")
    capacidad = input("Capacidad: ")

    # Estado inicial siempre DISPONIBLE
    estado = "DISPONIBLE"

    # Fecha actual
    fecha = datetime.now().strftime("%Y-%m-%d")

    # Abrimos el archivo en modo agregar
    with open("espacios.csv", mode="a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            espacio_id,
            nombre,
            tipo,
            capacidad,
            estado,
            fecha
        ])

    print("✅ Espacio registrado correctamente")


def listar_espacios():
    """
    Muestra todos los espacios registrados
    """

    with open("espacios.csv", mode="r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        print("\nLISTA DE ESPACIOS")
        for fila in lector:
            print(
                fila["espacio_id"],
                fila["nombre_espacio"],
                fila["tipo"],
                fila["capacidad"],
                fila["estado_actual"]
            )


def consultar_espacio():
    """
    Busca un espacio por ID
    """

    buscar_id = input("Ingrese ID del espacio: ")

    with open("espacios.csv", mode="r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            if fila["espacio_id"] == buscar_id:
                print("\nINFORMACIÓN DEL ESPACIO")
                for clave, valor in fila.items():
                    print(f"{clave}: {valor}")
                return

    print("❌ Espacio no encontrado")
