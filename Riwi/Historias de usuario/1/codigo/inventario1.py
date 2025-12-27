
# Solicita el nombre del usuario
name = input("Ingrese nombre proucto :")
# Solicita el precio del producto
while True:
    try:
        precio = float(input("Ingrese el precio: "))
        break
    except:
        print("Vuelve a preguntar: ")
# Solicita la cantidad del producto
while True:
    try:
        cantidad = int(input("Ingrese la cantidad: "))
        break
    except:
        print("Vuelve a preguntar: ")

costo_total = precio * cantidad
print(f"Producto: {name} | Precio: {precio} | Cantidad: {cantidad} | Total: {costo_total}")
