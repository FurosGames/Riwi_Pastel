# reservas.py
# Maneja solicitudes, aprobaciones y finalización de reservas

import csv
import json
from datetime import datetime

def cargar_configuracion():
    """
    Carga los límites desde configuracion.json
    """
    with open("configuracion.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo)["limites_por_tipo"]


def registrar_reserva():
    """
    Registra una solicitud de reserva
    """

    limites = cargar_configuracion()

    espacio_id = input("ID del espacio: ")
    nombre_usuario = input("Nombre del usuario: ")
    tipo_usuario = input("Tipo (ESTUDIANTE / DOCENTE / ADMINISTRATIVO): ")
    fecha_reserva = input("Fecha de reserva (YYYY-MM-DD): ")
    horas = int(input("Horas solicitadas: "))

    # Validar límite por tipo de usuario
    if horas > limites[tipo_usuario]:
        print("❌ Excede el límite permitido para este tipo de usuario")
        return

    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    mes = fecha_reserva.split("-")[1]
    anio = fecha_reserva.split("-")[0]

    with open("reservas.csv", mode="a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            datetime.now().timestamp(),  # ID único
            espacio_id,
            "",
            nombre_usuario,
            tipo_usuario,
            fecha_actual,
            fecha_reserva,
            horas,
            0,
            "NO",
            "PENDIENTE",
            mes,
            anio
        ])

    print("✅ Reserva registrada como PENDIENTE")


def finalizar_reserva():
    """
    Finaliza una reserva aprobada
    """

    reservas = []
    with open("reservas.csv", mode="r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            reservas.append(fila)

    for r in reservas:
        if r["estado"] == "APROBADA":
            print("Reserva ID:", r["reserva_id"])

    rid = input("ID de la reserva a finalizar: ")

    hora_inicio = int(input("Hora inicio real: "))
    hora_fin = int(input("Hora fin real: "))

    for r in reservas:
        if r["reserva_id"] == rid:
            horas_reales = hora_fin - hora_inicio
            r["horas_reales_usadas"] = horas_reales

            if horas_reales > int(r["horas_autorizadas"]):
                r["exceso_tiempo"] = "SI"

            r["estado"] = "FINALIZADA"

    # Guardar nuevamente el CSV
    with open("reservas.csv", mode="w", newline="", encoding="utf-8") as archivo:
        campos = reservas[0].keys()
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(reservas)

    print("✅ Reserva finalizada correctamente")
