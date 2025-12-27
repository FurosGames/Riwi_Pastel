# 📊 Diagrama de Flujo – Sistema AcadReserve

## 👨‍💻 Desarrollador

Samuel

---

## 📌 Introducción

Este documento explica **el diagrama de flujo completo del sistema AcadReserve**, usando **figuras estándar**, **comentarios claros** y **lenguaje sencillo**, pensado para:

* Personas que **no saben nada de programación**
* **Exámenes prácticos o teóricos**
* Explicar el funcionamiento del sistema paso a paso

Cada sección incluye:

* El **diagrama en texto**
* El **nombre de cada figura**
* Una **explicación detallada**

---

## 📐 Figuras usadas en el diagrama de flujo

| Figura        | Nombre           | Uso en el sistema                       |
| ------------- | ---------------- | --------------------------------------- |
| Óvalo         | Inicio / Fin     | Marca el comienzo o cierre del programa |
| Rectángulo    | Proceso          | Acción interna del sistema              |
| Paralelogramo | Entrada / Salida | Datos que ingresa o muestra el usuario  |
| Rombo         | Decisión         | Evalúa una condición (Sí / No)          |
| Flecha        | Flujo            | Indica el orden del proceso             |

> **Comentario:** Estas figuras son las oficiales y deben mencionarse en un examen.

---

## 🔐 Diagrama de Flujo 1 – Inicio de Sesión

### 📘 Objetivo

Verificar que solo el **administrador** pueda acceder al sistema.

```
(ÓVALO) INICIO
   ↓
(PARALELOGRAMO) Ingresar usuario y contraseña
   ↓
(RECTÁNGULO) Leer archivo usuarios.csv
   ↓
(ROMBO) ¿Credenciales válidas y rol ADMIN?
   ├── SÍ → (RECTÁNGULO) Acceder al menú principal
   └── NO → (RECTÁNGULO) Aumentar contador de intentos
                 ↓
          (ROMBO) ¿Intentos < 3?
             ├── SÍ → (PARALELOGRAMO) Pedir datos nuevamente
             └── NO → (ÓVALO) FIN DEL PROGRAMA
```

### 🧠 Comentarios explicativos

* El sistema **lee un archivo CSV**, no una base de datos
* Solo se permiten **3 intentos**
* Si falla, el programa se cierra por seguridad

---

## 📋 Diagrama de Flujo 2 – Menú Principal

### 📘 Objetivo

Permitir al administrador elegir qué acción realizar.

```
(RECTÁNGULO) Mostrar menú
   ↓
(PARALELOGRAMO) Leer opción del usuario
   ↓
(ROMBO) ¿Opción seleccionada?
   ├── Registrar espacio
   ├── Listar espacios
   ├── Consultar espacio
   ├── Registrar reserva
   ├── Finalizar reserva
   ├── Exportar reporte
   └── Salir
```

### 🧠 Comentarios

* El menú funciona dentro de un **bucle**
* Solo termina cuando el usuario elige **Salir**

---

## 🏫 Diagrama de Flujo 3 – Registrar Espacio Académico

### 📘 Objetivo

Guardar aulas, laboratorios o salas especiales.

```
(PARALELOGRAMO) Ingresar datos del espacio
   ↓
(RECTÁNGULO) Asignar estado = DISPONIBLE
   ↓
(RECTÁNGULO) Guardar datos en espacios.csv
   ↓
(PARALELOGRAMO) Mostrar mensaje de éxito
```

### 🧠 Comentarios

* Todo espacio **nace DISPONIBLE**
* La información se guarda en un **archivo CSV**

---

## 📅 Diagrama de Flujo 4 – Registrar Solicitud de Reserva

### 📘 Objetivo

Registrar una reserva respetando las reglas del sistema.

```
(PARALELOGRAMO) Ingresar ID del espacio
   ↓
(PARALELOGRAMO) Ingresar datos del usuario
   ↓
(PARALELOGRAMO) Ingresar fecha y horas solicitadas
   ↓
(RECTÁNGULO) Leer configuracion.json
   ↓
(ROMBO) ¿Horas solicitadas ≤ límite permitido?
   ├── SÍ → (RECTÁNGULO) Guardar reserva como PENDIENTE
   └── NO → (PARALELOGRAMO) Mostrar mensaje de rechazo
```

### 🧠 Comentarios

* Las reglas de tiempo **no están en el código**, están en JSON
* Si se excede el límite, la reserva se **rechaza automáticamente**

---

## ⏱️ Diagrama de Flujo 5 – Finalizar Reserva

### 📘 Objetivo

Registrar el uso real del espacio y controlar excesos.

```
(PARALELOGRAMO) Seleccionar reserva APROBADA
   ↓
(PARALELOGRAMO) Ingresar hora inicio y fin real
   ↓
(RECTÁNGULO) Calcular horas reales usadas
   ↓
(ROMBO) ¿Horas reales > horas autorizadas?
   ├── SÍ → (RECTÁNGULO) Exceso de tiempo = SI
   └── NO → (RECTÁNGULO) Exceso de tiempo = NO
   ↓
(RECTÁNGULO) Cambiar estado a FINALIZADA
(RECTÁNGULO) Liberar espacio (DISPONIBLE)
```

### 🧠 Comentarios

* Se controla el **abuso de tiempo**
* El espacio vuelve a estar disponible automáticamente

---

## 📤 Diagrama de Flujo 6 – Exportar Reporte CSV

### 📘 Objetivo

Generar reportes mensuales de reservas finalizadas.

```
(PARALELOGRAMO) Ingresar mes y año
   ↓
(RECTÁNGULO) Leer archivo reservas.csv
   ↓
(ROMBO) ¿Existen reservas FINALIZADAS?
   ├── SÍ → (RECTÁNGULO) Generar archivo CSV de reporte
   └── NO → (PARALELOGRAMO) Mostrar mensaje sin datos
```

### 🧠 Comentarios

* Solo se exportan reservas **FINALIZADAS**
* El archivo queda listo para Excel

---

## 🏁 Conclusión

El sistema AcadReserve usa **diagramas de flujo claros y estándar**, con:

* Decisiones bien definidas
* Procesos ordenados
* Persistencia de datos con CSV y JSON

Esto garantiza un sistema **fácil de entender, explicar y evaluar en un examen**.

---

## 🏆 Frase ideal para examen

> *“El sistema fue modelado usando diagramas de flujo con óvalos para inicio y fin, rectángulos para procesos, paralelogramos para entrada y salida de datos y rombos para decisiones, asegurando un flujo lógico y comprensible.”*
