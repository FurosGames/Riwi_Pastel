# 7. Máximo de una lista
# Crea una función max_lista(lista) sin usar max().

def max_numeros(numeros):
    if len(numeros) <= 0:
        return False
    else:
        # Si lo de arriba no secumple entonces se hace esto
        num = numeros[0]  #que empiece en la posicion 0 asumiendo que este es el mas mayor
        for numero in numeros:
            if numero > num:
                num = numero
                
        return num

numeros = [1, 2, 3, 4, 5, 6, 12, 7, 8, 9, 10]  

print(max_numeros(numeros))