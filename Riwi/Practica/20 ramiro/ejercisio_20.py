# 🧩 20. Suma hasta que se ingrese cero
# Solicita números al usuario y suma todos hasta que escriba 0.
# Luego muestra la suma total.

freno = -1
suma_total = 0

while freno < 0 :
    num = int(input("Ingrese un número aquí: "))
    if num == 0:
        print(f"la suma total es {suma_total}")
        freno = 1
    else:
        suma_total += num
        print(suma_total)
print(suma_total)

