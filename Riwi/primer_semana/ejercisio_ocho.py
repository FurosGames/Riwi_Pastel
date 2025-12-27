# Crea una función factorial(n) que calcule el factorial de un número.
num = int(input("Ingrese un numero entero para sacar su factorial"))

def factorial(a):
    if a == 0 or a == 1:
        return 1
    else:
        return a * factorial(a - 1)

resultado = factorial(num)
print(resultado)