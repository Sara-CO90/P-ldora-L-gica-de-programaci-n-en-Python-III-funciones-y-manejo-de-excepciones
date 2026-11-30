"""
Píldora #06 - Lógica de programación en Python III:
Funciones y manejo de excepciones.

Soluciones de los ejercicios de refuerzo.

Ejecución:
    python soluciones.py
"""


# ---------------------------------------------------------------------------
# Ejercicio 1 - Parámetros posicionales, por defecto y return
# ---------------------------------------------------------------------------
def nota_final(examen, practicas, peso_examen=0.6):
    """Calcula la nota final ponderando examen y prácticas.

    Args:
        examen: Nota del examen (parámetro posicional).
        practicas: Nota de las prácticas (parámetro posicional).
        peso_examen: Peso del examen entre 0 y 1 (por defecto 0.6).

    Returns:
        La nota final redondeada a 2 decimales.
    """
    return round(examen * peso_examen + practicas * (1 - peso_examen), 2)


# ---------------------------------------------------------------------------
# Ejercicio 2 - *args y **kwargs
# ---------------------------------------------------------------------------
def media(*numeros):
    """Devuelve la media de cualquier cantidad de números (*args)."""
    return sum(numeros) / len(numeros)


def ficha(**datos):
    """Muestra cualquier cantidad de datos con nombre (**kwargs) como 'clave: valor'."""
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")


# ---------------------------------------------------------------------------
# Ejercicio 3 - Scope local, scope global y docstrings
# ---------------------------------------------------------------------------
saldo = 100  # variable global


def retirar(cantidad):
    """Resta la cantidad y una comisión del saldo global y devuelve el saldo restante."""
    global saldo
    comision = 1  # variable local: solo existe dentro de la función
    saldo -= cantidad + comision
    return saldo


# ---------------------------------------------------------------------------
# Ejercicio 4 - try / except / else / finally
# ---------------------------------------------------------------------------
def dividir_cuenta(total, personas):
    """Calcula cuánto paga cada persona controlando los posibles errores.

    Args:
        total: Importe total de la cuenta.
        personas: Número de personas entre las que se divide.

    Returns:
        El pago por persona redondeado a 2 decimales, o None si hay un error.
    """
    try:
        pago = total / personas
    except ZeroDivisionError:
        print("Error: tiene que haber al menos una persona")
        return None
    except TypeError:
        print("Error: introduce números")
        return None
    else:
        return round(pago, 2)
    finally:
        print("Cálculo terminado")


# ---------------------------------------------------------------------------
# Ejecución de las pruebas
# ---------------------------------------------------------------------------
def main():
    """Ejecuta las pruebas de los cuatro ejercicios."""
    print("=== Ejercicio 1: parámetros posicionales, por defecto y return ===")
    print(nota_final(8, 6))
    print(nota_final(8, 6, 0.8))

    print("\n=== Ejercicio 2: *args y **kwargs ===")
    print(media(4, 6, 8))
    print(media(10, 5))
    ficha(nombre="Luis", edad=22, ciudad="Madrid")

    print("\n=== Ejercicio 3: scope local, global y docstrings ===")
    print(retirar(20))
    print(retirar(30))
    print(retirar.__doc__)

    print("\n=== Ejercicio 4: try / except / else / finally ===")
    print(dividir_cuenta(90, 4))
    print(dividir_cuenta(90, 0))
    print(dividir_cuenta("90", 3))


if __name__ == "__main__":
    main()
