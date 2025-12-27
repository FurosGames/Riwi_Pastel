# 🧩 16. Contador de vocales
# Pide una palabra y cuenta cuántas vocales tiene.
vocales = "aeiouáéíóú"
texto = input("Escribe una palabra: ").lower()

def contador_vocales(texto):
    contador = 0
    for i in texto:
        if i in vocales:
            contador += 1
    return contador
contador_final = contador_vocales(texto)
print(contador_final)