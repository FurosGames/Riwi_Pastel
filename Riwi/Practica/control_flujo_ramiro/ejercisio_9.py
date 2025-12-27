# 9. Supermercado “AhorroMax” — Descuentos y envío
# Cada producto cuesta $2.000.

# Reglas:

# 30 unidades → 15% descuento
# 10 unidades → 5% descuento
# Si el total después del descuento es < $50.000 → agregar $5.000 de envío
# Objetivo:
# Calcular y mostrar el total final a pagar.

while True:
    try:
        unidades_producto = int(input("Ingrese cuantas unidades de producto lleva: "))
        break
    except:
        print("Debes ingresar solo números")

precio = 2000
costo_total = unidades_producto * precio


if unidades_producto >= 30:
    costo_total = costo_total - (costo_total * 0.15)
    if costo_total < 50000:
        costo_total += 5000
elif unidades_producto >= 10:
    costo_total = costo_total - (costo_total * 0.05)
    if costo_total < 50000:
        costo_total += 5000
else:
    costo_total += 5000


print(costo_total)
    
    
    