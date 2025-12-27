# main.py
# Punto de entrada del sistema AcadReserve

from auth import login
from espacios import registrar_espacio, listar_espacios, consultar_espacio
from reservas import registrar_reserva, finalizar_reserva
from reportes import exportar_reporte

if login():
    while True:
        print("""
        1. Registrar espacio
        2. Listar espacios
        3. Consultar espacio
        4. Registrar reserva
        5. Finalizar reserva
        6. Exportar reporte
        0. Salir
        """)

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            registrar_espacio()
        elif opcion == "2":
            listar_espacios()
        elif opcion == "3":
            consultar_espacio()
        elif opcion == "4":
            registrar_reserva()
        elif opcion == "5":
            finalizar_reserva()
        elif opcion == "6":
            exportar_reporte()
        elif opcion == "0":
            break
        else:
            print("❌ Opción inválida")
