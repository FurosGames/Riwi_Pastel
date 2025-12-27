# 4. Heladería “Frosty” — Sabor y topping
# Sabores y precios:

# chocolate → $4.000
# vainilla → $3.500
# Topping (opcional):

# cuesta $1.000
# Validaciones:

# Si el usuario ingresa un sabor que no existe → "Sabor no disponible"
# Si el sabor es válido, preguntar si quiere topping y calcular total.

chocolate = 4000
vainilla = 3500 
valor_topping = 1000

topping = input("¿deseas topping? si/no ")
while True:
    print("Los sabores de helados que existen son estos: Chocolate y Vainilla")
    print()
    helado_usuario = input("Ingrese el sabor de helado que deseas: ").lower()

    if helado_usuario == "chocolate" and topping == "si":
        costo_total = chocolate + valor_topping
        print(f"precio {costo_total}")
        break
    
    elif helado_usuario == "chocolate" and topping == "no":
        costo_total = chocolate
        print(f"precio {costo_total}")
        break
    
    if helado_usuario == "vainilla" and topping == "si":
        costo_total = vainilla + valor_topping
        print(f"precio {costo_total}")
        break  
          
    elif helado_usuario == "vainilla" and topping == "no":
        costo_total = vainilla
        print(f"precio {costo_total}")
        break
    
    elif helado_usuario != "chocolate" and helado_usuario != "vainilla":
        print("Sabor no disponible")
