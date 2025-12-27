# 🧩 14. Determinar si un año es bisiesto
# Pide un año y verifica si es bisiesto.
# (Regla: divisible por 4, pero no por 100, salvo que también sea divisible por 400.)

ano = int(input("Ingrese el año: "))
if ano % 4 == 0:
    print("vamos bien, entro el primer if")
    if ano % 100 == 0:
        if ano % 400 == 0:
            print("el año es bisiesto caso especial 400")
        else:
            print("No es bisiesto (divisible por 100 pero no por 400)")
    else: 
        print("Es biciesto")
else:
    print("No es biciesto")