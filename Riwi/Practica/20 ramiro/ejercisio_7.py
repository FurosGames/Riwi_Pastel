# 🧩 7. Validar edad
# Solicita la edad del usuario y muestra un mensaje:

# “Eres menor de edad” si tiene menos de 18 años.
# “Eres mayor de edad” si tiene 18 o más.

edad = int(input("ingrese su edad: "))

if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")