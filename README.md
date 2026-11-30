# Píldora #06 · Lógica de programación en Python III: Funciones y manejo de excepciones

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Tema](https://img.shields.io/badge/Python%20Core-P%C3%ADldora%20%2306-informational)

## 📌 Introducción

En esta píldora aprendemos a **modularizar el código en funciones reutilizables** y a **blindar la ejecución frente a errores inesperados en tiempo de ejecución**.

Las funciones permiten escribir una lógica una sola vez y reutilizarla, recibiendo datos mediante parámetros (posicionales, por defecto, `*args` y `**kwargs`) y devolviendo resultados con `return`. Además, veremos dónde "vive" cada variable (scope local y global) y cómo documentar las funciones con docstrings.

Por último, estudiamos el manejo de excepciones con los bloques `try`, `except`, `else` y `finally`, que permiten capturar errores de forma controlada para que el programa no se detenga de golpe.

### Objetivos de aprendizaje

- Definir funciones con parámetros posicionales, por defecto y retorno.
- Recibir un número variable de argumentos con `*args` y `**kwargs`.
- Entender el ámbito de variables (scope local vs. global) y documentar con docstrings.
- Capturar errores de forma controlada con `try`, `except`, `else` y `finally`.

---

## 📂 Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `Presentacion_Funciones_y_manejo_de_excepciones.pptx` | Presentación del tema con la teoría y ejemplos de cada concepto. |
| `Píldora Funciones y manejo de excepciones.ipynb` | Notebook de Jupyter (creado en Visual Studio Code) con los ejercicios de refuerzo. |
| `soluciones.py` | Script con las soluciones de los ejercicios, listo para ejecutar. |
| `README.md` | Este documento. |

---

## 📚 Temario cubierto

1. **Parámetros posicionales**: se asignan según el orden en que se pasan los argumentos.
2. **Parámetros por defecto**: tienen un valor asignado que se usa si no se pasa el argumento.
3. **Valor de retorno (`return`)**: devuelve un resultado para poder guardarlo o usarlo después.
4. **`*args`**: recibe cualquier cantidad de argumentos posicionales, agrupados en una tupla.
5. **`**kwargs`**: recibe cualquier cantidad de argumentos con nombre, agrupados en un diccionario.
6. **Scope local**: variables creadas dentro de una función, que solo existen ahí.
7. **Scope global**: variables creadas fuera de las funciones, accesibles desde todo el archivo (para modificarlas dentro de una función se usa `global`).
8. **Docstrings**: texto entre comillas triples en la primera línea de una función que explica lo que hace.
9. **`try / except / else / finally`**: captura controlada de errores en tiempo de ejecución.

---

## ✅ Resumen de `soluciones.py`

El script contiene la solución de los cuatro ejercicios de refuerzo y una función `main()` que los ejecuta todos:

| Ejercicio | Función | Conceptos que practica |
|---|---|---|
| 1 | `nota_final(examen, practicas, peso_examen=0.6)` | Parámetros posicionales, parámetro por defecto y `return`. |
| 2 | `media(*numeros)` y `ficha(**datos)` | `*args` para calcular una media y `**kwargs` para mostrar una ficha de datos. |
| 3 | `retirar(cantidad)` | Variable global `saldo`, variable local `comision`, palabra clave `global` y docstring. |
| 4 | `dividir_cuenta(total, personas)` | `try`, `except` (`ZeroDivisionError` y `TypeError`), `else` y `finally`. |

**Salida esperada:**

```
=== Ejercicio 1: parámetros posicionales, por defecto y return ===
7.2
7.6

=== Ejercicio 2: *args y **kwargs ===
6.0
7.5
nombre: Luis
edad: 22
ciudad: Madrid

=== Ejercicio 3: scope local, global y docstrings ===
79
48
Resta la cantidad y una comisión del saldo global y devuelve el saldo restante.

=== Ejercicio 4: try / except / else / finally ===
Cálculo terminado
22.5
Error: tiene que haber al menos una persona
Cálculo terminado
None
Error: introduce números
Cálculo terminado
None
```

> 💡 En el ejercicio 4, "Cálculo terminado" aparece **antes** del resultado porque `finally` se ejecuta antes de que la función devuelva su valor.

---

## 🚀 Cómo usar el material

### 1. Clonar el repositorio

```bash
git clone https://github.com/TU-USUARIO/pildora-06-funciones-excepciones.git
cd pildora-06-funciones-excepciones
```

### 2. Ejecutar el script de soluciones

```bash
python soluciones.py
```

En macOS o Linux puede que tengas que usar `python3 soluciones.py`.

### 3. Abrir los ejercicios de refuerzo

1. Abre la carpeta del repositorio en **Visual Studio Code**.
2. Abre el archivo `Píldora Funciones y manejo de excepciones.ipynb`.
3. Selecciona un kernel de Python (arriba a la derecha) y ejecuta las celdas con **Shift + Enter**.

Se recomienda intentar resolver los ejercicios antes de consultar `soluciones.py`.

---

## ⚙️ Requisitos

- **Python 3.8 o superior** (recomendado Python 3.10+). Comprueba tu versión con:
  ```bash
  python --version
  ```
- **Git**, para clonar el repositorio.
- Para el notebook (`.ipynb`):
  - **Visual Studio Code** con las extensiones **Python** y **Jupyter**, o bien
  - **Jupyter Notebook / JupyterLab** (`pip install notebook`).

`soluciones.py` no necesita ninguna librería externa: solo usa Python estándar.

