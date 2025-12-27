# 📘 Chuleta de Examen – Python

> Documento de apoyo permitido para examen.
> **Énfasis fuerte en manejo de archivos (`.csv`, `.txt`, `.json`) documentado en Markdown (`.md`).**

---

## 1️⃣ Manejo de Archivos en Python (MUY IMPORTANTE)

Python permite leer y escribir archivos usando la función `open()` y el administrador de contexto `with`.

```python
with open("archivo.txt", "r") as f:
    contenido = f.read()
```

### 📌 Modos de apertura

| Modo | Descripción             |
| ---- | ----------------------- |
| `r`  | Lectura                 |
| `w`  | Escritura (sobrescribe) |
| `a`  | Añadir                  |
| `x`  | Crear archivo           |
| `b`  | Binario                 |

---

## 2️⃣ Manejo de Archivos `.txt`

### ✍️ Escribir en un `.txt`

```python
with open("datos.txt", "w", encoding="utf-8") as f:
    f.write("Hola mundo\n")
```

### 📖 Leer un `.txt`

```python
with open("datos.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

### 📄 Leer línea por línea

```python
with open("datos.txt") as f:
    for linea in f:
        print(linea.strip())
```

### Métodos importantes

* `read()`
* `readline()`
* `readlines()`
* `write()`
* `writelines()`

---

## 3️⃣ Manejo de Archivos `.csv`

📦 Módulo: `csv`

```python
import csv
```

### ✍️ Escribir CSV

```python
with open("personas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["nombre", "edad"])
    writer.writerow(["Ana", 20])
```

### 📖 Leer CSV

```python
with open("personas.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for fila in reader:
        print(fila)
```

### 📊 CSV como diccionario

```python
with open("personas.csv") as f:
    reader = csv.DictReader(f)
    for fila in reader:
        print(fila["nombre"])
```

### Funciones clave

* `csv.reader()`
* `csv.writer()`
* `csv.DictReader()`
* `csv.DictWriter()`

---

## 4️⃣ Manejo de Archivos `.json`

📦 Módulo: `json`

```python
import json
```

### ✍️ Guardar JSON

```python
datos = {"nombre": "Luis", "edad": 25}

with open("datos.json", "w") as f:
    json.dump(datos, f, indent=4)
```

### 📖 Leer JSON

```python
with open("datos.json", "r") as f:
    datos = json.load(f)
    print(datos["nombre"])
```

### Convertir JSON ↔ Python

| Python | JSON   |
| ------ | ------ |
| dict   | object |
| list   | array  |
| str    | string |
| int    | number |

---

## 5️⃣ Markdown (`.md`) para Documentar Archivos

Markdown sirve para **documentar procesos, archivos y resultados**.

### 📌 Ejemplo documentando un CSV

```md
## Archivo personas.csv

| nombre | edad |
|------|------|
| Ana | 20 |
| Luis | 25 |
```

### 📌 Ejemplo documentando JSON

````md
```json
{
  "nombre": "Luis",
  "edad": 25
}
````

````

### 📌 Ejemplo documentando TXT

```md
Contenido del archivo:

- Línea 1: Hola
- Línea 2: Mundo
````

---

## 6️⃣ Uso de `try-except` en Archivos

```python
try:
    with open("archivo.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("Archivo no encontrado")
```

---

## 7️⃣ Ejemplos Combinados (EXAMEN)

### Leer CSV y guardar JSON

```python
import csv, json

personas = []

with open("personas.csv") as f:
    reader = csv.DictReader(f)
    for fila in reader:
        personas.append(fila)

with open("personas.json", "w") as f:
    json.dump(personas, f, indent=4)
```

---

## 8️⃣ Buenas Prácticas

✅ Usar `with open()`
✅ Manejar errores con `try-except`
✅ Documentar resultados en `.md`
✅ Usar `encoding="utf-8"`

---

## 9️⃣ Resumen Rápido

| Tipo | Módulo   | Uso                 |
| ---- | -------- | ------------------- |
| TXT  | built-in | Texto plano         |
| CSV  | csv      | Tablas              |
| JSON | json     | Datos estructurados |
| MD   | Markdown | Documentación       |

---

📌 **Tip de examen:** si no sabes qué usar → TXT simple, CSV para tablas, JSON para datos complejos.
