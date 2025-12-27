# 5. Librería “El Saber” — Descuento estudiante + cupón
# Cada libro cuesta $25.000.

# Reglas:

# Si es estudiante → 15% de descuento
# Si además tiene cupón "LIBRO10" → 10% adicional sobre el valor ya descontado
# Si no es estudiante, el cupón no aplica.
# Si ingresa cupón incorrecto, ignorarlo.
# Objetivo:
# Mostrar total final a pagar.

# Cantidad de libros
while True:
    try:
        cantidad = int(input("Cuantos libros: "))
        if cantidad > 0:
            break
        else:
            print("ingresa de nuevo la cantidad, recuerda solo número mayor a 0")    
    except:
        print("Vueve a ingresar la cantidad de libro que desees")
        
# Pregunta si es estudiante    
while True:
    opcion = input("¿Eres estudianteeee? ").lower()
    if opcion in ["si", "no"]: break
    
# Cupon del usuario
cupon_usuario = input("Ingrese el cupón: ")

# precio de cada unidad de libro
precio_unidad = 25000

# total de costo
total = cantidad * precio_unidad

# para aplicar los descuentos
total_compra = 0

if opcion == 'si':
    total_compra = total * 0.85
    if cupon_usuario == "LIBRO10":
        # total_compra = total * 0.75
        total_compra = total_compra - (total_compra * 0.10)
else:
    total_compra = total

print(f"El costo total de la compra es {total_compra} pesos, por {cantidad} de libros")
