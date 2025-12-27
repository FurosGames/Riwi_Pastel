# reportes.py
# Genera reportes por mes y año

import csv

def exportar_reporte():
    mes = input("Mes (MM): ")
    anio = input("Año (YYYY): ")

    resultados = []

    with open("reservas.csv", mode="r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            if (
                fila["estado"] == "FINALIZADA"
                and fila["mes"] == mes
                and fila["anio"] == anio
            ):
                resultados.append(fila)

    if not resultados:
        print("❌ No hay datos para ese período")
        return

    nombre_archivo = f"reporte_reservas_{anio}_{mes}.csv"

    with open(nombre_archivo, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=resultados[0].keys())
        escritor.writeheader()
        escritor.writerows(resultados)

    print(f"✅ Reporte generado: {nombre_archivo}")
