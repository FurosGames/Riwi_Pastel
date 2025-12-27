# 6. Contar vocales
# Crea una función contar_vocales(texto) que retorne cuántas vocales tiene.


vocales = "aeiouáéíóú"
texto = input("Escribe una palabra: ").lower()

def contar_vocales (texto):
   contador = 0
   for i in texto:
      if i in vocales:
         contador += 1
   return contador
contador_final = contar_vocales(texto)
print(contador_final)
