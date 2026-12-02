"""
Modelo de datos del gestor de gastos.

Contiene la clase Gasto y las funciones que validan los datos que
ingresa el usuario (fecha, monto, textos).
"""

import re
from datetime import datetime

# Patrón regex para fechas con formato dd/mm/aaaa (ej: 05/11/2026)
PATRON_FECHA = r"\d{2}/\d{2}/\d{4}"


def validar_fecha(texto):
    """
    Devuelve la fecha como objeto datetime si es válida; si no, tira ValueError.

    Se valida en dos pasos:
    1. Con regex, que el formato sea dd/mm/aaaa.
    2. Con datetime, que la fecha exista de verdad (31/02/2026 no existe).
    """
    texto = texto.strip()
    if not re.fullmatch(PATRON_FECHA, texto):
        raise ValueError("La fecha debe tener el formato dd/mm/aaaa (ej: 05/11/2026)")
    try:
        return datetime.strptime(texto, "%d/%m/%Y")
    except ValueError:
        raise ValueError(f"La fecha {texto} no existe en el calendario")


def validar_monto(texto):
    """
    Convierte el texto en un número positivo; si no se puede, tira ValueError.

    Acepta coma o punto como separador decimal ("1500,50" o "1500.50").
    """
    texto = texto.strip().replace(",", ".")
    try:
        monto = float(texto)
    except ValueError:
        raise ValueError("El monto debe ser un número (ej: 1500 o 1500,50)")
    if monto <= 0:
        raise ValueError("El monto debe ser mayor a cero")
    return round(monto, 2)


def validar_texto(texto, campo):
    """Devuelve el texto sin espacios de más; tira ValueError si está vacío."""
    texto = texto.strip()
    if texto == "":
        raise ValueError(f"La {campo} no puede estar vacía")
    return texto


def formatear_pesos(monto):
    """Formatea un número como pesos argentinos: 1234567.5 -> '$ 1.234.567,50'."""
    return f"$ {monto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


class Gasto:
    """Representa un gasto: fecha, categoría, descripción y monto."""

    def __init__(self, fecha, categoria, descripcion, monto):
        # Validamos al crear el objeto: así nunca puede existir un Gasto inválido
        self.fecha = validar_fecha(fecha)
        self.categoria = validar_texto(categoria, "categoría").capitalize()
        self.descripcion = validar_texto(descripcion, "descripción")
        self.monto = validar_monto(str(monto))

    def fecha_texto(self):
        """Devuelve la fecha como texto dd/mm/aaaa."""
        return self.fecha.strftime("%d/%m/%Y")

    def a_diccionario(self):
        """Convierte el gasto en un diccionario, listo para guardar en el CSV."""
        return {
            "fecha": self.fecha_texto(),
            "categoria": self.categoria,
            "descripcion": self.descripcion,
            "monto": self.monto,
        }

    def __str__(self):
        return (f"{self.fecha_texto()} | {self.categoria:<14} | "
                f"{self.descripcion:<25} | {formatear_pesos(self.monto):>14}")
