# 10. Invertir cadena
# Crea una función invertir(texto) que retorne el texto al revés sin usar slicing.
# ¿Qué es len? es una función integrada, para devolver la cantidad de elementos de un objeto (Longitud)
# Estructura del range(inicio, fin, paso)
# el primer 1 es para posicionarnos en la última posición
# ya que el range siempre se detiene un paso antes, si ponemos 0 termina en 1, si ponemos -1 llega 0 la posición inicial
# ya que range siempre va sumando por eso el último -1
texto = (input("texto aquí: "))
text_invertido = ""
for i in range(len(texto) - 1, -1, -1):
    text_invertido = text_invertido + texto[i]
print(text_invertido)