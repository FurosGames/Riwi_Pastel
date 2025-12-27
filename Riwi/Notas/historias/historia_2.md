# Módulo 1 – Semana 2
## Soporte temático (M1S2)

### `return`
La palabra clave **`return`** se utiliza para **devolver resultados desde una función**.

- Permite reutilizar el resultado de una función en cualquier parte del código.
- Una función puede devolver **uno o varios valores**.
- Cuando se ejecuta `return`, la función **finaliza su ejecución**.

### Colecciones
Las **colecciones** permiten almacenar y organizar múltiples datos dentro de una misma estructura.

#### Listas
- Son **secuencias mutables** de elementos.
- Pueden contener distintos tipos de datos.
- Permiten agregar, eliminar o modificar elementos después de su creación.
- El orden de los elementos **sí importa**.
- Para acceder al último elemento utilizamos
```py
lista = [1, 2, 3, 4, 5, 6, 7, 9, 10
print(lista[-1])]
```
#### Listas de listas
```py
lista_de_listas = [[1, 2] [3, 4]]
print(lista_de_listas[1][0])
```
#### Listas - Slicing (rebanado) de listas
```py
lista1 = [1, 2, 3, 4, 5]
print(lista1[1,4]) # 2, 3, 4
print(lista1[:3]) # 1, 2, 3
print(lista1[3:]) # 4, 5
print(lista1[:]) # copiar una lista
print(lista1[desde:hasta:paso])
print(lista1[::2]) # copiar una lista de inicio a fin y recorrer de 2 en 2
print(lista1[::-1]) # copiar una lista de fin a inicio y recorrer de 2 en 2
```
#### Modificar
Para modificar una lista lo hacemos de la siguiente manera, parecido a una variable
```py
lista2 = [1, 2, 3, 4, 5]
lista2[0] = 20
print(lista2) # Ahora la poscion 0 vale 20
```
#### Añadir a una lista
Existen dos formas de añadir a una lista, el resultado es el mismo, pero es mejor la segunda forma
```py
lista3 = [1, 2, 3, 4, 5]
lista3 = lista3 + [6, 7, 8]
```
```py
lista3 = [1, 2, 3, 4, 5]
lista3 += [6, 7, 8]
```
#### Recuperar la longitud de una lista, utilizamos el metodo len
```py
lista4 = [1, 2, 3, 4, 5]
print("La longitud de la lista", len(lista4)) # Nos dice cuantos elementos tiene
```
#### Metodos para las listas
**Agregar un elemento a una lista:** para añadir un elemento al final de la lista utilizamos **_.append()_** si queremos añadir el archivo en la posición que deseemos utilizamos **_.insert()_** 
```py
lista5 = [1, 2, 3, 4, 5]
lista.append(6) # La lista quedara así 1 2 3 4 5 6, solo acepta un parametro
```
En el caso de insertar, seria de esta manera:
```py
lista6 = [1, 2, 3, 4, 5]
lista.insert(0, 0) # El primer valor seria el idx y el segundo, seria el valor a ingresar, quedaria asi: 0 1 2 3 4 5 acepta solo dos parametros
```
Se les conoce como metodo, a las propiedades de la listas, que acepta parametro y se llaman por .metodo(argumentos)

Para añadir elementos al final de la lista utilizamos **_.extend_**
```py
lista7 = [1, 2, 3, 4, 5]
lista7.extend([6, 7, 8, 9]) # La lista quedaria asi 1 2 3 4 5 6 7 8 9
```

**Eliminar elementos de una lista**
Para eliminar la primera aparición de un elemento en una lista utilizamos **_.remove()_**
```py
lista8 = [1, 2, 3, 4, 5, 1]
lista8.remove(1) # La lista quedaria asi: 2 3 4 5 1
```

Para eliminar el útlimo elemento de una lista o cualquier elemento segun su indice utilizamo **_pop_**
```py
lista9 = [1, 2, 3, 4, 5, 1]
lista9.pop() # Automaticamente lo toma como un -1 y borra el último elemento ubicado en el último indice
lista9.pop(1) # Ahora el que se borra seria el 2 elemento ubicado en el indice 2
```
Para eliminar todos los elementos de una lista
```py
lista10 = [1, 2, 3, 4, 5, 1]    
lista10.clear() # Elimina todos los elementos de una lista
```
Tambien podemos utilizar **_del_** para eliminar elementos de una lista, ademas de eliminar en un rango
```py
lista11 = ['a', 'b', 'c', 'd']
del lista11[1:2] # Aca indicamos de donde hasta donde se borra, La regla de oro: "Incluye el primero, excluye el último"
```
**Ordenar elementos de una lista**
Para ordenar una lista utilizamos el metodo **_.sort_**
```py
number = [1, 2, 3, 4, 5, 6]
number.sort() # Esto devolvera la lista modificada, la original
```
Para ordenar una lista creando una nueva lo hacemos de la siguiente manera:
```py
number = [1, 2, 3, 4, 5, 6]
sorted_number = sort(number) # Esto devolvera una copia de la lista ya ordenada
```
**Saber cuantas veces se repite un elemento**
Para saber cuantas veces se repite un elemento de una lista utilizamos el metodo .count
```py
letras = ['a', 'b', 'c', 'd','c', 'd']
print(len(letras))
print(letras.count('d'))
```
Para comprobar si hay un elemento en una lista, hacemos lo siguiente:
```py
print('a' in letras)
```
 ![Listas](../recursos/listas.jpg)

### Tuplas
Las tuplas son secuencias oedenadas inmutables de elementos, son esenciales cuando el conjunto de elementos son estaticos no van a variar.

La sintaxis para una **Tupla** es la siguiente:
```py
nombreTupla = (elemento1, elemento2, elemento3)
```
Para acceder a un elemento por su indice lo hacemos de la siguiente manera:
```py
ciudad = ("Medellin", "Bogota", "Cali")
print (ciudad[0]) # El resultado dara Medellin
```

### Diccionarios

 