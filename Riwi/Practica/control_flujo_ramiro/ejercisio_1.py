# La panadería de Don Pancho vende pan a $300 cada uno.
# Reglas:
# Si compra más de 20 panes → 10% descuento
# Si compra más de 50 panes → 20% descuento
# Si ingresa una cantidad negativa → mostrar "Cantidad inválida"
# Objetivo:
# Calcular y mostrar el total a pagar.

while True:
    try:
        cantidad = int(input("¿Cuantos panes deseas llevar? "))
        if cantidad < 0:
            print("Cantidad inválida")
        else:
            break    
    except:
        print("Solo debes ingresar números")

precio = 300
total = 0    
if cantidad >= 50:
    total = (cantidad * precio)* 0.80
elif cantidad >= 20:
    total = (cantidad * precio)* 0.90
else:
    total = cantidad * precio
    
print(f"el total a pagar es {total}")