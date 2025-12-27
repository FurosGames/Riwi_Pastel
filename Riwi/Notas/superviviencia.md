# 📘 Pastel para Examen – Programación (Python)

Este documento está diseñado como **material de apoyo permitido para examen**. Contiene **explicaciones claras**, **sintaxis**, **métodos importantes** y **10 ejemplos diferentes por tema**, enfocados en **Python**.

---

## 1️⃣ Ciclos (Loops)

Los ciclos permiten **repetir un bloque de código** mientras se cumpla una condición o mientras se recorren elementos.

### 🔹 Tipos de ciclos en Python

* `for`: Recorre secuencias (listas, tuplas, rangos, diccionarios)
* `while`: Se ejecuta mientras una condición sea verdadera

### 🔹 Métodos y funciones útiles

* `range()`
* `break`
* `continue`
* `enumerate()`
* `len()`

### ✅ Ejemplos (10)

```python
# 1
for i in range(5): print(i)

# 2
for letra in "Hola": print(letra)

# 3
for i in range(1, 11, 2): print(i)

# 4
numeros = [1, 2, 3]
for n in numeros: print(n)

# 5
for i in range(5):
    if i == 3: break
    print(i)

# 6
for i in range(5):
    if i == 2: continue
    print(i)

# 7
i = 0
while i < 3:
    print(i)
    i += 1

# 8
contador = 5
while contador > 0:
    print(contador)
    contador -= 1

# 9
for indice, valor in enumerate(["a", "b", "c"]):
    print(indice, valor)

# 10
for i in range(len([10,20,30])):
    print(i)
```

---

## 2️⃣ Try – Except (Manejo de Errores)

Permite **evitar que el programa se detenga** cuando ocurre un error.

### 🔹 Estructura

```python
try:
    # código peligroso
except Error:
    # qué hacer si ocurre
else:
    # si no hay error
finally:
    # siempre se ejecuta
```

### 🔹 Tipos comunes de errores

* `ValueError`
* `ZeroDivisionError`
* `TypeError`
* `FileNotFoundError`

### ✅ Ejemplos (10)

```python
# 1
try:
    x = int("a")
except ValueError:
    print("Error de valor")

# 2
try:
    print(10/0)
except ZeroDivisionError:
    print("No se puede dividir por cero")

# 3
try:
    lista = [1,2]
    print(lista[5])
except IndexError:
    print("Índice fuera de rango")

# 4
try:
    print(5 + "a")
except TypeError:
    print("Error de tipo")

# 5
try:
    open("archivo.txt")
except FileNotFoundError:
    print("Archivo no encontrado")

# 6
try:
    x = int("10")
except:
    print("Error")
else:
    print(x)

# 7
try:
    x = 5
finally:
    print("Siempre se ejecuta")

# 8
try:
    pass
except Exception as e:
    print(e)

# 9
try:
    print(100/5)
except ZeroDivisionError:
    print("Error")
else:
    print("Correcto")

# 10
try:
    int("abc")
except ValueError as e:
    print(e)
```

---

## 3️⃣ Funciones

Una función es un **bloque de código reutilizable**.

### 🔹 Sintaxis

```python
def nombre(parámetros):
    return resultado
```

### 🔹 Tipos

* Sin parámetros
* Con parámetros
* Con retorno
* Con valores por defecto

### ✅ Ejemplos (10)

```python
# 1
def saludar(): print("Hola")

# 2
def suma(a, b): return a + b

# 3
def cuadrado(x): return x * x

# 4
def mostrar(nombre): print(nombre)

# 5
def resta(a, b=5): return a - b

# 6
def multiplicar(a, b): return a * b

# 7
def es_par(n): return n % 2 == 0

# 8
def longitud(texto): return len(texto)

# 9
def mayor(a, b): return a if a > b else b

# 10
suma_lambda = lambda a, b: a + b
```

---

## 4️⃣ Colecciones: Listas, Tuplas y Diccionarios

### 🔹 Listas (mutables)

```python
lista = [1, 2, 3]
```

Métodos: `append()`, `remove()`, `pop()`, `sort()`, `len()`

### 🔹 Tuplas (inmutables)

```python
tupla = (1, 2, 3)
```

Métodos: `count()`, `index()`

### 🔹 Diccionarios (clave : valor)

```python
dic = {"nombre": "Ana", "edad": 20}
```

Métodos: `keys()`, `values()`, `items()`, `get()`

### ✅ Ejemplos (10)

```python
# 1
lista = [1,2,3]
lista.append(4)

# 2
lista.remove(2)

# 3
print(lista[0])

# 4
tupla = (10,20,30)
print(tupla[1])

# 5
print(tupla.count(10))

# 6
dic = {"a":1, "b":2}
print(dic["a"])

# 7
dic["c"] = 3

# 8
for clave in dic.keys(): print(clave)

# 9
for valor in dic.values(): print(valor)

# 10
for k,v in dic.items(): print(k,v)
```

---

## 5️⃣ Manejo de Archivos (CSV, JSON, TXT)

### 🔹 Archivos TXT

```python
archivo = open("datos.txt", "w")
archivo.write("Hola")
archivo.close()
```

### 🔹 Archivos CSV

```python
import csv
```

### 🔹 Archivos JSON

```python
import json
```

### ✅ Ejemplos (10)

```python
# 1
f = open("a.txt", "w")
f.write("Hola")
f.close()

# 2
f = open("a.txt", "r")
print(f.read())
f.close()

# 3
with open("a.txt", "a") as f:
    f.write(" Mundo")

# 4
import csv
with open("datos.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Nombre", "Edad"])

# 5
with open("datos.csv", "r") as f:
    lector = csv.reader(f)
    for fila in lector: print(fila)

# 6
import json
data = {"nombre":"Ana", "edad":20}

# 7
with open("datos.json", "w") as f:
    json.dump(data, f)

# 8
with open("datos.json", "r") as f:
    print(json.load(f))

# 9
with open("texto.txt") as f:
    for linea in f: print(linea)

# 10
try:
    open("noexiste.txt")
except FileNotFoundError:
    print("Archivo no existe")
```

---

📌 **Consejo para el examen**: Usa este pastel para recordar **estructura, sintaxis y métodos**, no para copiar sin entender 😉

¡Éxitos en tu examen! 💪📚
