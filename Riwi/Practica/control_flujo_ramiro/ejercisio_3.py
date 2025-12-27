# 3. Gimnasio “Solo Leveling Fit” — Motivación + Bono
# Pedir cuántos días entrenó esta semana.

# Reglas:

# ≥ 4 días → "¡Excelente disciplina!" + gana 1 punto de energía
# 2 o 3 días → "Bien, pero puedes dar más"
# 0 o 1 día → "No aflojes, tú puedes mejorar"
# Objetivo:
# Mostrar mensaje y si aplica, los puntos ganados.

while True:
    try:
        dias_entrenados = int(input("Ingrese los días que entreno en la semana: "))
        if 0 <= dias_entrenados <= 7:
            break
        else:
            print("Ingrese de nuevo los dias, recuerda que una semana tiene 7 días")    
    except:
        print("Ingrese un dato númerico entero")

puntos_ganados = 0
if dias_entrenados >= 4:
        puntos_ganados = 1
        print(f"¡Excelente disciplina! Haz ganado {puntos_ganados} punto de energía")
elif dias_entrenados >= 2:
        print("Bien, pero puedes dar más")
else:
        print("No aflojes, tú puedes mejorar")
 
    