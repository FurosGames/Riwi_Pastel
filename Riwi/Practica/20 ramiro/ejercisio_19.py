# 🧩 19. Repetir palabra
# Pide una palabra y un número entero.
# Muestra la palabra repetida tantas veces como indique el número.
texto = input("Escribe un texto")
num = int(input("Ingrese un número"))
contador = 0

while contador <= num:
    contador += 1
    print(texto)