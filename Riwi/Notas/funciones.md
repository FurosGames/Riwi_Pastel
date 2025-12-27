**Introducción a las funciones**
Las funciones en python son bloques de codigo reutilizable, diseñados para realizar una tarea especifica, cada función tiene un nombre unico y se invoca mediante ese nombre cuando se requiere
ejecutar su logica interna.

Para poder ejecutar la logica interna de una funcion, se debe llamar:

``` py
def saludo():
    print("¡Hola a todos!")

# se debe llamar, para que se ejecute
saludo()
```

### Argumentos y Parámetros
Los paramentros van dentro de los parentesis, se utilizan para recibir información.
Los argumentos son los valores que se le pasan a una funcion, cuando le enviamos una información.

### Argumentos arbitrarios
*args nos funciona para meter cantidades de datos en un solo parametro, este lo empaqueta, los elementos en una tupla  

**kwargs lo mismo que *args pero los empaqueta como diccionarios

### Declaracion return
Nos permite, devolver un resultado en el punto de llamada

### Variables locales y globales
**Las variasbles locales:** son aquellas que estan dentro de una función y solo serviran en esta.
**Las variasbles globales:** son aquellas que estan fuera de una función y sirven para todo tipo, ademas de funciones.

### Ambito de variable
Se refiere al contexto en que la variable puede ser referenciada o modificada, los más conocidos son el ambito _local y global_ 

### Funciones recursivas
Son aquellas que en su ejecución se llaman asi mismas
