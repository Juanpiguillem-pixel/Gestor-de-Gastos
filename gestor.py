"""
Gestor de gastos por consola.

Permite registrar gastos, verlos, totalizarlos por categoría y ver
estadísticas. Los datos se guardan en un archivo CSV para no perderlos
al cerrar el programa.

Uso:
    python gestor.py
"""

import csv
import os

from gasto import (Gasto, formatear_pesos, validar_fecha, validar_monto,
                   validar_texto)

ARCHIVO = "gastos.csv"
COLUMNAS = ["fecha", "categoria", "descripcion", "monto"]


# ---------------------------------------------------------------------------
# Guardar y cargar del archivo CSV
# ---------------------------------------------------------------------------

def cargar_gastos(ruta=ARCHIVO):
    """Lee el CSV y devuelve una lista de objetos Gasto.

    Si el archivo no existe (primera vez que se usa), devuelve una lista vacía.
    Si alguna fila está dañada, la saltea y avisa, sin cortar el programa.
    """
    gastos = []
    if not os.path.exists(ruta):
        return gastos

    with open(ruta, encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        # start=2 porque la fila 1 del archivo es el encabezado
        for numero_fila, fila in enumerate(lector, start=2):
            try:
                gastos.append(Gasto(fila["fecha"], fila["categoria"],
                                    fila["descripcion"], fila["monto"]))
            except (ValueError, KeyError, TypeError) as error:
                print(f"Aviso: se salteó la fila {numero_fila} del archivo ({error})")
    return gastos


def guardar_gastos(gastos, ruta=ARCHIVO):
    """Escribe todos los gastos en el CSV (reemplaza el contenido anterior)."""
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUMNAS)
        escritor.writeheader()
        for gasto in gastos:
            escritor.writerow(gasto.a_diccionario())


# ---------------------------------------------------------------------------
# Cálculos (no imprimen nada: devuelven resultados, así se pueden testear)
# ---------------------------------------------------------------------------

def total_por_categoria(gastos):
    """Devuelve un diccionario {categoría: total}, ordenado de mayor a menor."""
    totales = {}
    for gasto in gastos:
        totales[gasto.categoria] = totales.get(gasto.categoria, 0) + gasto.monto
    return dict(sorted(totales.items(), key=lambda par: par[1], reverse=True))


def total_por_mes(gastos):
    """Devuelve un diccionario {'aaaa-mm': total}, ordenado por mes."""
    totales = {}
    for gasto in gastos:
        mes = gasto.fecha.strftime("%Y-%m")
        totales[mes] = totales.get(mes, 0) + gasto.monto
    return dict(sorted(totales.items()))


def estadisticas(gastos):
    """Devuelve un diccionario con estadísticas básicas de los gastos."""
    montos = [g.monto for g in gastos]
    total = sum(montos)
    ordenados = sorted(montos)
    n = len(ordenados)
    if n % 2 == 1:
        mediana = ordenados[n // 2]
    else:
        mediana = (ordenados[n // 2 - 1] + ordenados[n // 2]) / 2
    return {
        "cantidad": n,
        "total": total,
        "promedio": total / n,
        "mediana": mediana,
        "mayor": max(gastos, key=lambda g: g.monto),
    }


# ---------------------------------------------------------------------------
# Opciones del menú (interactúan con el usuario)
# ---------------------------------------------------------------------------

def pedir_dato(mensaje, validar):
    """Pide un dato hasta que sea válido (patrón: validar entrada con while).

    `validar` es una función que devuelve el dato limpio o tira ValueError.
    """
    while True:
        texto = input(mensaje)
        try:
            return validar(texto)
        except ValueError as error:
            print(f"  ✗ {error}. Probá de nuevo.")


def agregar_gasto(gastos):
    print("\n--- Nuevo gasto ---")
    # Validamos campo por campo, así el usuario corrige solo el dato que falló
    fecha = pedir_dato("Fecha (dd/mm/aaaa): ", validar_fecha)
    categoria = pedir_dato("Categoría (ej: Comida, Transporte): ",
                           lambda t: validar_texto(t, "categoría"))
    descripcion = pedir_dato("Descripción: ",
                             lambda t: validar_texto(t, "descripción"))
    monto = pedir_dato("Monto: ", validar_monto)

    gasto = Gasto(fecha.strftime("%d/%m/%Y"), categoria, descripcion, monto)
    gastos.append(gasto)
    guardar_gastos(gastos)   # se guarda al instante: no se pierde si se corta el programa
    print(f"  ✓ Gasto guardado: {gasto.descripcion} por {formatear_pesos(gasto.monto)}")


def ver_gastos(gastos):
    print("\n--- Todos los gastos ---")
    if not gastos:
        print("Todavía no hay gastos cargados.")
        return
    print(f"{'Fecha':<10} | {'Categoría':<14} | {'Descripción':<25} | {'Monto':>14}")
    print("-" * 73)
    for gasto in sorted(gastos, key=lambda g: g.fecha):
        print(gasto)
    print("-" * 73)
    total = sum(g.monto for g in gastos)
    print(f"{'TOTAL':<57}{formatear_pesos(total):>16}")


def ver_total_por_categoria(gastos):
    print("\n--- Total por categoría ---")
    if not gastos:
        print("Todavía no hay gastos cargados.")
        return
    totales = total_por_categoria(gastos)
    total_general = sum(totales.values())
    for categoria, total in totales.items():
        porcentaje = total / total_general * 100
        barra = "█" * round(porcentaje / 4)    # un bloque cada 4%
        print(f"{categoria:<14} {formatear_pesos(total):>14}  {porcentaje:5.1f}%  {barra}")


def ver_estadisticas(gastos):
    print("\n--- Estadísticas ---")
    if not gastos:
        print("Todavía no hay gastos cargados.")
        return
    e = estadisticas(gastos)
    print(f"Cantidad de gastos: {e['cantidad']}")
    print(f"Total gastado:      {formatear_pesos(e['total'])}")
    print(f"Gasto promedio:     {formatear_pesos(e['promedio'])}")
    print(f"Gasto mediano:      {formatear_pesos(e['mediana'])}")
    print(f"Gasto más grande:   {e['mayor'].descripcion} "
          f"({formatear_pesos(e['mayor'].monto)}, {e['mayor'].fecha_texto()})")
    print("\nTotal por mes:")
    for mes, total in total_por_mes(gastos).items():
        print(f"  {mes}: {formatear_pesos(total)}")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------

def main():
    gastos = cargar_gastos()
    print("=== GESTOR DE GASTOS ===")
    print(f"Se cargaron {len(gastos)} gastos de {ARCHIVO}")

    opciones = {
        "1": agregar_gasto,
        "2": ver_gastos,
        "3": ver_total_por_categoria,
        "4": ver_estadisticas,
    }

    while True:
        print("\n1) Agregar gasto  2) Ver gastos  3) Total por categoría  "
              "4) Estadísticas  5) Salir")
        opcion = input("Elegí una opción: ").strip()
        if opcion == "5":
            print("¡Hasta luego! Tus gastos quedaron guardados.")
            break
        elif opcion in opciones:
            opciones[opcion](gastos)
        else:
            print("Opción inválida, elegí un número del 1 al 5.")


# Solo arranca el menú si se ejecuta este archivo directamente
if __name__ == "__main__":
    main()
