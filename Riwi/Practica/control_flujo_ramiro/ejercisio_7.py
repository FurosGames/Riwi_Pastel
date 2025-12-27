# 7. Restaurante “El Sabor Colombiano” — Menú + bebida opcional + IVA
# Menú base: $12.000
# Opciones de bebida:
# sí → $3.000
# no → $0
# Impuesto:
# Aplicar IVA del 8% al total final.
# Objetivo:
# Mostrar el valor con IVA incluido.

# Saludo
print("Bienvenido a nuestro  restuarante, El Sabor Colombiano")

# Pregunta si quiere bebida
while True:
    bebida = input("¿Deseas una bebida, esta tiene un costo adiccional? si/no ").lower()
    if bebida in ["si", "no"]: break

# Costo menú base
costo_total = 12000 * 1.08

# Condición si bebida o no
if bebida == 'si':
    costo_total += 3000

print(f"el costo total de la comida con iva incluido es de {costo_total}")
    
