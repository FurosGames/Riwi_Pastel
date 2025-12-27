# 6. Parqueadero “RapidCar” — Tarifa escalonada
# Tarifas:

# 0 a 5 horas: $2.000 por hora
# 5 horas → $2.000 x hora + multa fija de $5.000
# Validaciones:

# No permitir números negativos.
# Mostrar el valor total a pagar.

while True:
    try:
        parqueadero = int(input("Ingrese el tiempo que duro estacionado: "))
        if parqueadero < 0:
            print("Vuelve a ingresar el tiempo que duraste en el parqueadero")
        else:
            break
    except:
        print("Ingresa un valor númerico, intenta de nuevo")
        
# costo total del tiempo en el parquedero
precio = parqueadero * 2000

# condicional para sumarle la multa
if parqueadero > 5:
    precio += 5000

print(f"el número total de horas fue {parqueadero} y el costo de este fue {precio} pesos")
    
    
    
        