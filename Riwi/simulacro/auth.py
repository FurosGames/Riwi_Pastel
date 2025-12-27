# auth.py
# Este archivo se encarga SOLO del inicio de sesión

import csv

def login():
    """
    Función que valida el inicio de sesión del administrador
    Retorna True si el login es correcto
    Retorna False si falla 3 veces
    """

    intentos = 0  # Contador de intentos fallidos

    while intentos < 3:
        usuario = input("Usuario: ")
        contrasena = input("Contraseña: ")

        # Abrimos el archivo usuarios.csv
        with open("usuarios.csv", mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            # Recorremos cada fila del CSV
            for fila in lector:
                # Validamos usuario, contraseña y rol
                if (
                    fila["usuario"] == usuario
                    and fila["contrasena"] == contrasena
                    and fila["rol"] == "ADMIN"
                ):
                    print("✅ Inicio de sesión exitoso")
                    return True  # Login correcto

        # Si llega aquí, es porque falló
        intentos += 1
        print(f"❌ Credenciales incorrectas. Intento {intentos}/3")

    # Si falla 3 veces
    print("⛔ Demasiados intentos. Programa finalizado.")
    return False
