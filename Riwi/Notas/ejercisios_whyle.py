# Objetivo: Crea un programa que imprima una cuenta regresiva del 10 al 1 y, al finalizar, imprima "¡Despegue! 🚀".

# contador = int(input("Ingrese ún numero entero: "))
# while contador > 0:
#     print(contador)
#     contador -= 1 #es muy importante para evitar el bucle infinito 
# else:
#     print("¡Despegue! 🚀")

# Objetivo: El programa debe preguntar al usuario: "¿Cuál es la capital de Francia?".
#El bucle debe repetirse una y otra vez hasta que el usuario escriba "París".
# while True:
#     capital_francia = "paris"
#     capital = input("Ingrese la capital de Francia: ").lower()
#     if capital != capital_francia:
#         print("La capital es incorrecta")
#     else:
#         print(f"La capital que escribiste es correcta, esta es la capital que escribiste {capital}")
#         break

# pares = [num for num in [1, 2, 3, 4, 5,] if num % 2 == 0]
numeros = [1, 2, 3, 4, 5,]
pares = [num for num in numeros if num % 2 == 0]
print(pares)