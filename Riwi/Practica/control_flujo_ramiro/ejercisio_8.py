# 8. Empresa “TecnoPlus” — Evaluación compuesta
# El usuario ingresa dos notas (0.0 - 5.0):

# Prueba técnica → 70%
# Prueba lógica → 30%
# Cálculo:

# Condiciones:

# nota_final ≥ 3 → "Aprobado"
# 2 ≤ nota_final < 3 → "Revisión"
# < 2 → "Reprobado"
# Validar que las notas estén dentro del rango 0.0 - 5.0.

while True:
    try:
        prueba_tecnica = float(input("Ingrese nota de Prueba Técnica (0.0 - 5.0): "))
        if prueba_tecnica < 0 or prueba_tecnica > 5:
            print("Ingrese un numero que vaya desde 0 hasta 5 maximo")
        break
    except ValueError:
        print("El valor debe ser numérico")

while True:
    try:
        prueba_logica = float(input("Ingrese nota de Prueba lógica (0.0 - 5.0): "))
        if prueba_logica < 0 or prueba_logica > 5:
            print("Ingrese un numero que vaya desde 0 hasta 5 maximo")
        break
    except ValueError:
        print("El valor debe ser numérico")
        
nota_final = (prueba_tecnica * 0.7) + (prueba_logica * 0.3)

if nota_final >= 3:
    print(f"Aprobado, nota final {nota_final}")
elif nota_final >= 2 and nota_final < 3:
    print(f"Revisiòn, nota final {nota_final}")
else:
    print(f"Reprobado, nota final {nota_final}")
    