# 12. Fibonacci
# Crea una función fibonacci(n) que retorne la serie hasta n elementos
# python automaticamente vien con un salto de linea en el print, por lo que si queremos todo en una sola linea, al poner end=" " le decimos a python, Oye, cuando termines de imprimir, no saltes de línea. En su lugar, pon un espacio en blanco y quédate ahí mismo
# no solo puedes poner espacios, tambien puedes poner (, ---- o nada)

cantidad = int(input("ingrese hasta donde quiere que llegue el teorema de fibonacci: "))
def teorema_fibonacci(num):
    print("Teorema de fibonacci")
    a = 0
    b = 1
    for i in range(num):
        print(a, end=" ")
        suma = a + b
        a = b
        b = suma
teorema_fibonacci(cantidad)

