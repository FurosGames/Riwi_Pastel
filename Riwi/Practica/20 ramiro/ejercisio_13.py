# 🧩 13. Validar contraseña
# Pide al usuario que escriba una contraseña.
# Si coincide con “python123”, muestra “Acceso concedido”, de lo contrario, “Acceso denegado”.
contrasena = "python123"
contrasena_usuario = input("ingrese la contraseña: ")

if contrasena == contrasena_usuario:
    print("Acceso concedido")
else:
    print("Acceso denegado")
