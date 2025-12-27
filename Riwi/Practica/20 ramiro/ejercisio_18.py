# 🧩 18. Validar número dentro de un rango
# Pide un número y verifica si está entre 1 y 100.
num = int(input("Ingrese un número: "))
if num in range(1, 101):
    print("El número esta")
else:
    print("El NO número esta")
    
