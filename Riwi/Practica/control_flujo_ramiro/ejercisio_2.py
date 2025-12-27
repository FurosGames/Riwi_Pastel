# 2. Cine “La Estrella” — Tarifas por edad
# Pedir la edad del cliente:

# Edad	Precio
# < 5 años	Entrada gratis
# 5 a 11	$5.000
# 12 a 59	$8.000
# ≥ 60	$4.000 (descuento adulto mayor)
# Condiciones adicionales:

# Si la edad es negativa, mostrar un error.
# Objetivo:
# Mostrar el precio de la entrada.

while True:
    try:
        edad = int(input("Ingrese su edad: "))
        if edad <= 0:
            print("Ingrese de nuevo su edad")
        else:
            break
    except:
        print("Ingre de nuevo su edad, parece que algo estuvo mal")

precio_entrada = 0 
if edad >= 60:
    precio_entrada = 4000 
elif edad >= 12:
    precio_entrada = 8000
elif edad >= 5:
    precio_entrada = 5000
else:
    edad < 5

print(f"Según tú edad, la tarifa te cuesta lo siguiente {precio_entrada} pesos")

        

    