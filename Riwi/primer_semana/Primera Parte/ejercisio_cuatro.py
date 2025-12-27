# 4. Número par
# Crea una función es_par(n) que retorne True si es par, False si no.

def es_par():
    number = float(input("Ingrese un numero: "))
    if number % 2 == 0:
        print("true")
    else:
        print("false")
        
es_par()