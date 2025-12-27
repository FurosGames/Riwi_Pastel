## bucles while
Nos permiten ejecutar un bloque de código repetidamente mientras se cumpla una condición.

la estructura del while es la siguiente:
1. Utilizamos la palabra reservada _while_
1. Luego utilizamos la _condicion_ seguido de :
1. 
Debe de haber una condicional de salida, para que no sea infinita

``` py
contador = 0
while contador <= 5:
    contador += 1
```

## Bucles o Ciclos For
Nos permiten ejecutar un bloque de código repetidamente mientras ITERA un iterable o una lista.
``` py

frutas = ["manzana", "pera", "mandarina"]
for fruta in frutas:
    print(frutas)
    #El resultado es el siguiente:
    # manzana
    # pera
    # mandarina

```

Su función general es recorrer, como dice arriba cosas iterables, como cadenas de texto, listas.

``` py
cadena = "Samuel"
for letra in cadena:
    print(letra)
    #El resultado es el siguiente:
    # S
    # a
    # m
    # u
    # e
    # l
```
## Recuperar el índice con For
se utiliza _enumerate()_ para enumerar las propiedades de lo que iteramos, **_indice = 0, 1, 2, 3 y valor = frutas_**

``` py
frutas = ["manzana", "pera", "mandarina"]
for index, fruta in enumerate(frutas)
    print(f"El índice es {index} y la fruta es {fruta}")
```
## Bucles For anidados
Se utiliza para tener _for_ dentro de _for_ 

``` py
letras = "A","B","C"
numeros = [1, 2, 3]
for letra in letras:
    for numero in numeros:  
        print(f"{letra}{numero}")
        # El resultado es el siguiente:
        # A1
        # A2
        # A3
        # B1
        # B2
        # B3
        # C1
        # C2
        # C3
```
## Uso de Break y Continuo
El break se utiliza cuando le ponemos una condición y esta se cumple, ya no es necesario continuar y para todo el ciclo.
Continue hace un salto, evitar que proccese una condicion como tal.
``` py
animales = ["perro","gato","leon","oso"]
for idx, animal in enumerate(animales):
    if animal == "loro":
        print(animal)
        break
    else:
        print("no esta el animal, intenta de nuevo")
        break
```
## Compresión de listas _list comprehensión_
Hacer en una sola línea de código el bulce **for** hacer una lista en una sola linea de codigo
``` py
# pares = [num for num in [1, 2, 3, 4, 5,] if num % 2 == 0]
numeros = [1, 2, 3, 4, 5,]
pares = [num for num in numeros if num % 2 == 0]
print(pares)
```

## Uso de Range
Permite crear un rango de números. **_NO ES UNA LISTA [1, 2, 3, 4]_** en lugar de crea la lista de números, los crea a medida que los utilizemos, cuando necesitemos acceder a él, bajo de manda
```py
range(2,10) #Hace que empiece del 2 al 10
range(2,10,2) #Hace que empiece del 2 al 10 y que recorra de 2 en 2
```

## for al recorrer una diccionario
Cuando un for itera sobre un diccionario, normalmente devuelve las claves
<!-- diccionario = "clave": valor -->
```py
dic = {"a": 1, "b": 2, "c": 3}
for x in dic:
    print(x)
    # el resultado es el siguiente
    # a
    # b
    # c
```
otra manera de recorrer los for de manera semantica
```py
for clave in dic.keys():
    print(clave)
    # El resultado es el mismo
```
Para que itere sobre los valores lo hacemos de la siguiente manera:
```py
dic = {"a": 1, "b": 2, "c": 3}
for valor in dic.values():
    print(valor)
    # El resultado serian los valores
    # 1
    # 2
    # 3
```
Para iterar sobre clave y valor lo hacemos de la siguiente manera:
```py
dic = {"a": 1, "b": 2, "c": 3}
for clave, valor in dic.items():
    print(clave, valor)
    # El resultado seria clave valor, clave valor, etc
    # a 1
    # b 2
    # c 3
```
