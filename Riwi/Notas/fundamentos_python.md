<!-- Módulo 1: Fundamentos de programación con pyhton -->
# Semana 1

## Lección 1

### **¿Qué es la algoritmia?** 
Son una serie de pasos ordenados y finitos, que resuelven un problema determinado.
El algortimo se divide en 3 partes esenciales las cuales son:
1. Entrada: Son los datos o información que el algoritmo recibe para realizar su tarea.
1. Proccesamiento: Consiste en la secuencia de pasos lógicos que el algoritmo realiza para transformar los datos
de entrada en un resultado o salida deseada.
1. Salida: Son los datos ya transformados después del procceso

### **¿Qué es un diagrama de flujo?** 
Una herramiento que nos facilita planificar y comunicar como se va a resolver un problema, mediante un algoritmo.

**Símbolos Básicos** 
1. Óvalo = Inicio y Fin
1. Rectángulo = Procceso (Calculo o Acción)
1. Rombo = Decisión(sí/no, verdadero/falso)
1. Flechas = Indican el orden de la ejecución
1. Paralelogramo = Entrada **"pedir o leer datos"** o salida de datos **"Mostrar datos"**

![Imagen](https://img.genially.com/66172044a04ff10020f2ac86/00285845-8c67-47a3-b5f9-fc0528b6b7bf.png)

**Principios Fundamentales de la programación** 
Los cuatro pilares que debemos conocer antes de programar
1. **Impresión de mensajes:** Comunicar resultados o instrucciones al usuario.
1. **Variables:** Espacio de memoria donde se almacenan datos
1. **Operaciones matemáticas y lógicas:** Procesos para transformar los datos: sumas, multiplicaciones, comparaciones.
1. **Toma de decisiones:** Condicionales que permiten elegir acciones según una condición. 

<!-- Contenido teórico que te servirá para sentar las bases sobre el tema de la semana -->
## Soporte temático

### **Mensajes, variables y operaciones básicas** 
Ingreso de datos por consola:

```py
nombre = input("Ingresar nombre")
apellido = input("Ingresa tú primer apellido")
edad = input("Ingresar tu edad")

print(f "Hola soy {nombre} {apellido} y tengo {edad} años.")
```

### **Tipo de datos en Python** 
Estos son los tipos de datos en Python:

1. Números enteros **int**
1. Números decimales **float**
1. Cadenas de texto **str**
1. Boleanos **bool**
1. Tipos de datos compuestos como **listas, tuplas y diccionarios**

```
DATO CURIOSO:
Si queremos saber el tipo de valor, guardado en una variable utilizamos "type(variable)" se usa para determinar el tipo de un objeto. Cuando llamas a type(variable) con un objeto como argumento, devuelve el tipo de ese objeto.

```
### **Colecciones** 
Permiten a los desarolladores agrupar y organizar datos de maneras más complejas, **_las listas y tuplas son colecciones ordenadas de elementos, mientras los diccionarios son colecciones desordenadas de pares clave-valor_**

1. **Listas:** Se agrupan por corchetes []

``` py
name_list = ["fresa", "mango", "pera", "manzana", "banano"]
```

2. **Tuplas:** Se agrupan por paréntesis ()

``` py
name_tuplas = ("Madrid", "Bogota", "Paris") 
```

3. **Diccionario:** Se agrupan con llaves {}

``` py
name_diccionario0 = {
    "nombre" : "Pepito"
    "apellido" : "Pérez"
}
```
```py
name_list = ["fresa", "mango", "pera", "manzana", "banano"]
Para imprimir el tipo se utiliza el siguiente termino _print(type(frutas).__name__)
resultado = lista, tipo de archivo
```
### **Operadores en Python**
Python te ofrece una amplia gama de operadores aritméricos y lógicos, que nos permiten realizar cálculos matemáticos y tomar decisiones lógicas en sus programas.

**Operadores aritméticos**
Nos permiten hacer cálculos y operaciones matemáticas de manera eficiente y precisa.

![operadores](./recursos/operadores.jpg)

**Operadores relacionales**
Son muy importantes en la programación, ya que nos permiten, hacer comparaciones entre valores y tomar decisiones en base a esos resultados. Estos operadores comparan dos valores y devuelven un resultado booleano según el resultado de la comparación.

![operadores](./recursos/operadores_relacionales.jpg)

**Operadores lógicos**
Son herramientas fundamentales que permiten realizar operaciones booleanas _verdadero o falso_ y tomar decisiones en el código. Estos operados incluyen el and, or y not, y se utilizan ampliamente en estructuras de control como condicionales y bucles para determinar el flujo de ejecución del programa.

![operadores](./recursos/operadores_logicos.jpg)
