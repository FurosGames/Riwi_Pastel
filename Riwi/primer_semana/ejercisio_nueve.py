# 9. Número primo
# Crea una función es_primo(n) que retorne True o False.
num = int(input("ingresa un número: "))
def es_primo(numero):
    if numero <= 1:
        return False
    else:
        for i in range(2,numero):
            
            
        return True
es_primo(num)
resultado = es_primo(num)
print(resultado)