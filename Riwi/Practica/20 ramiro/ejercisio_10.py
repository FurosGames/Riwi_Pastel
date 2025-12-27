# 🧩 10. Validar número positivo o negativo
# Pide un número y muestra si es positivo, negativo o cero.

num = int(input("Ingrese un número: "))
if num > 0:
    print(f"el {num} es positivo")
elif num < 0:
    print(f"el {num} negativo")
else:
    print(f"el número que escribiste es: {num}")
