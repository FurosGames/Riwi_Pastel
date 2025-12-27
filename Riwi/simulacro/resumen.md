# 📘 AcadReserve – Sistema de Gestión de Reservas Académicas

## 👨‍💻 Desarrollador

Samuel

---

## 📌 Descripción general

**AcadReserve** es una aplicación de consola desarrollada en **Python** que permite administrar **espacios académicos** (aulas, laboratorios y salas especiales) y gestionar **reservas académicas**, cumpliendo reglas de tiempo según el tipo de usuario.

El sistema usa **archivos CSV y JSON** para guardar la información, ideal para un **examen práctico**, ya que no requiere base de datos.

---

## ▶️ Cómo ejecutar el programa

1. Abrir una terminal en la carpeta del proyecto
2. Ejecutar:

```bash
python main.py
```

⚠️ **Importante:** Todos los archivos `.py`, `.csv` y `.json` deben estar en la misma carpeta.

---

## 📂 Archivos requeridos

* `usuarios.csv` → Usuario administrador
* `espacios.csv` → Espacios académicos
* `reservas.csv` → Reservas del sistema
* `configuracion.json` → Reglas de tiempo

---

## ⚙️ Reglas del sistema

* Inicio de sesión obligatorio
* Máximo 3 intentos
* Límites de horas por tipo de usuario
* Control de estados de espacios y reservas
* Persistencia en CSV y JSON

---

## 📁 Estructura del proyecto

```
acadreserve/
│── main.py
│── auth.py
│── espacios.py
│── reservas.py
│── reportes.py
│── configuracion.json
│── usuarios.csv
│── espacios.csv
│── reservas.csv
│── README.md
```

---

## 📄 configuracion.json

```json
{
  "limites_por_tipo": {
    "ESTUDIANTE": 2,
    "DOCENTE": 4,
    "ADMINISTRATIVO": 6
  }
}
```

🔹 Define las horas máximas permitidas por reserva según el tipo de usuario.

---

## 📄 usuarios.csv

```csv
usuario,contrasena,rol
admin,1234,ADMIN
```

🔹 Solo existe un administrador.
🔹 No se permiten registros nuevos.

---

## 📄 auth.py – Autenticación

```python
# auth.py
# Este archivo maneja el inicio de sesión del administrador

import csv  # Permite trabajar con archivos CSV


def login():
    """
    Valida el inicio de sesión leyendo usuarios.csv
    Permite solo 3 intentos
    """

    intentos = 0  # Contador de intentos fallidos

    while intentos < 3:
        usuario = input("Usuario: ")
        contrasena = input("Contraseña: ")

        # Abrimos el archivo de usuarios
        with open("usuarios.csv", mode="r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            # Recorremos cada fila
            for fila in lector:
                # Validamos usuario, contraseña y rol
                if fila["usuario"] == usuario and fila["contrasena"] == contrasena and fila["rol"] == "ADMIN":
                    print("✅ Inicio de sesión exitoso")
                    return True

        # Si falla el intento
        intentos += 1
        print(f"❌ Credenciales incorrectas ({intentos}/3)")

    print("⛔ Demasiados intentos. Programa finalizado.")
    return False
```

---

## 📄 espacios.py – Gestión de espacios

```python
# espacios.py
# Gestiona aulas, laboratorios y salas especiales

import csv
from datetime import datetime


def registrar_espacio():
    """Registra un nuevo espacio académico"""

    espacio_id = input("ID del espacio: ")
    nombre = input("Nombre del espacio: ")
    tipo = input("Tipo (AULA / LABORATORIO / SALA_ESPECIAL): ")
    capacidad = input("Capacidad: ")

    estado = "DISPONIBLE"  # Estado inicial
    fecha = datetime.now().strftime("%Y-%m-%d")

    with open("espacios.csv", mode="a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([espacio_id, nombre, tipo, capacidad, estado, fecha])

    print("✅ Espacio registrado")


def listar_espacios():
    """Lista todos los espacios registrados"""

    with open("espacios.csv", mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            print(fila)


def consultar_espacio():
    """Busca un espacio por su ID"""

    buscar = input("ID del espacio: ")

    with open("espacios.csv", mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            if fila["espacio_id"] == buscar:
                print(fila)
                return

    print("❌ Espacio no encontrado")
```

---

## 📄 reservas.py – Gestión de reservas

```python
# reservas.py
# Maneja solicitudes, aprobación y finalización de reservas

import csv
import json
from datetime import datetime


def cargar_configuracion():
    """Carga los límites desde configuracion.json"""
    with open("configuracion.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo)["limites_por_tipo"]


def registrar_reserva():
    """Registra una solicitud de reserva"""

    limites = cargar_configuracion()

    espacio_id = input("ID del espacio: ")
    usuario = input("Nombre del usuario: ")
    tipo = input("Tipo de usuario: ")
    fecha = input("Fecha (YYYY-MM-DD): ")
    horas = int(input("Horas solicitadas: "))

    if horas > limites[tipo]:
        print("❌ Excede el límite permitido")
        return

    mes = fecha.split("-")[1]
    anio = fecha.split("-")[0]

    with open("reservas.csv", mode="a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            datetime.now().timestamp(), espacio_id, "", usuario, tipo,
            datetime.now().strftime("%Y-%m-%d"), fecha, horas,
            0, "NO", "PENDIENTE", mes, anio
        ])

    print("✅ Reserva registrada como PENDIENTE")


def finalizar_reserva():
    """Finaliza una reserva aprobada"""

    reservas = []

    with open("reservas.csv", mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            reservas.append(fila)

    rid = input("ID de la reserva: ")
    inicio = int(input("Hora inicio real: "))
    fin = int(input("Hora fin real: "))

    for r in reservas:
        if r["reserva_id"] == rid:
            horas = fin - inicio
            r["horas_reales_usadas"] = horas
            if horas > int(r["horas_autorizadas"]):
                r["exceso_tiempo"] = "SI"
            r["estado"] = "FINALIZADA"

    with open("reservas.csv", mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=reservas[0].keys())
        escritor.writeheader()
        escritor.writerows(reservas)

    print("✅ Reserva finalizada")
```

---

## 📄 reportes.py – Exportar reportes

```python
# reportes.py
# Genera reportes en CSV por mes y año

import csv


def exportar_reporte():
    mes = input("Mes (MM): ")
    anio = input("Año (YYYY): ")

    datos = []

    with open("reservas.csv", mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            if fila["estado"] == "FINALIZADA" and fila["mes"] == mes and fila["anio"] == anio:
                datos.append(fila)

    if not datos:
        print("❌ No hay datos")
        return

    nombre = f"reporte_reservas_{anio}_{mes}.csv"

    with open(nombre, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=datos[0].keys())
        escritor.writeheader()
        escritor.writerows(datos)

    print(f"✅ Reporte generado: {nombre}")
```

---

## 📄 main.py – Programa principal

```python
# main.py
# Punto de entrada del sistema

from auth import login
from espacios import registrar_espacio, listar_espacios, consultar_espacio
from reservas import registrar_reserva, finalizar_reserva
from reportes import exportar_reporte

if login():
    while True:
        print("""
        1. Registrar espacio
        2. Listar espacios
        3. Consultar espacio
        4. Registrar reserva
        5. Finalizar reserva
        6. Exportar reporte
        0. Salir
        """)

        opcion = input("Opción: ")

        if opcion == "1": registrar_espacio()
        elif opcion == "2": listar_espacios()
        elif opcion == "3": consultar_espacio()
        elif opcion == "4": registrar_reserva()
        elif opcion == "5": finalizar_reserva()
        elif opcion == "6": exportar_reporte()
        elif opcion == "0": break
        else: print("❌ Opción inválida")
```

---

## 🚀 Posibles mejoras futuras

* Interfaz gráfica
* Múltiples usuarios
* Base de datos
* Control de cancelaciones
