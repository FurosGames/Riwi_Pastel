# 🧩 17. Tabla de multiplicar
# Pide un número y muestra su tabla de multiplicar del 1 al 10.
num = int(input("Ingrese un número: "))

for i in range(0, 11):
    tabla_multiplicar = num * i
    print(f"{num} por {i} es igual a {tabla_multiplicar}")