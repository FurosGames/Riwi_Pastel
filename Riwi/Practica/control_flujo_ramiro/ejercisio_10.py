# 10. Club “Noche Estelar” — Acceso + validación documento
# Pedir edad y documento.

# Reglas:

# Edad ≥ 18 → puede entrar solo si tiene documento.
# Edad < 18 → "Entrada denegada"
# Edad ≥ 18 pero sin documento → "Debe presentar documento"
# Objetivo:
# Mostrar si la persona puede ingresar o no.

# Nos aseguremos que si escriba un numero 
while True:
    try:
        edad = int(input("ingrese su edad: "))
        break
    except:
        print("debes escribir un numuero entero")
        
# Nos aseguremos que responda si tiene documento en mano
while edad >= 18:
    id_usuario = input("tienes tu documento en mano si/no reponde: ").lower()
    if id_usuario in ["si", "no"]: break
    
if edad >= 18: 
    if edad >= 18 and id_usuario == 'si':
        print("puede entrar")
    else:
        print("Debe presentar documento")
else:
    print("Entrada denegada")
    
    
    
