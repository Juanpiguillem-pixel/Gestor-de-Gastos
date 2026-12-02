"""
Tests automáticos del gestor de gastos.

Ejecutar con:
    pip install pytest
    pytest
"""

import pytest

from gasto import Gasto, formatear_pesos, validar_fecha, validar_monto
from gestor import (cargar_gastos, estadisticas, guardar_gastos,
                    total_por_categoria, total_por_mes)


# --- Validaciones ----------------------------------------------------------

def test_fecha_valida():
    assert validar_fecha("05/11/2026").day == 5


@pytest.mark.parametrize("fecha", ["5/11/2026", "2026-11-05", "05/11/26", "hola", ""])
def test_fecha_formato_invalido(fecha):
    with pytest.raises(ValueError):
        validar_fecha(fecha)


def test_fecha_inexistente():
    with pytest.raises(ValueError):
        validar_fecha("31/02/2026")


def test_monto_acepta_coma_y_punto():
    assert validar_monto("1500,50") == 1500.5
    assert validar_monto("1500.50") == 1500.5


@pytest.mark.parametrize("monto", ["abc", "-100", "0", ""])
def test_monto_invalido(monto):
    with pytest.raises(ValueError):
        validar_monto(monto)


def test_formatear_pesos():
    assert formatear_pesos(1234567.5) == "$ 1.234.567,50"


# --- Clase Gasto -----------------------------------------------------------

def test_gasto_normaliza_categoria():
    g = Gasto("01/12/2026", "  comida ", "Super", "2500")
    assert g.categoria == "Comida"


def test_gasto_vacio_tira_error():
    with pytest.raises(ValueError):
        Gasto("01/12/2026", "", "Super", "2500")


# --- Cálculos --------------------------------------------------------------

@pytest.fixture
def gastos():
    return [
        Gasto("01/11/2026", "Comida", "Supermercado", "30000"),
        Gasto("15/11/2026", "Transporte", "SUBE", "10000"),
        Gasto("02/12/2026", "Comida", "Verdulería", "5000"),
    ]


def test_total_por_categoria(gastos):
    assert total_por_categoria(gastos) == {"Comida": 35000, "Transporte": 10000}


def test_total_por_mes(gastos):
    assert total_por_mes(gastos) == {"2026-11": 40000, "2026-12": 5000}


def test_estadisticas(gastos):
    e = estadisticas(gastos)
    assert e["total"] == 45000
    assert e["mediana"] == 10000
    assert e["mayor"].descripcion == "Supermercado"


# --- Archivo CSV -----------------------------------------------------------

def test_guardar_y_cargar(tmp_path, gastos):
    ruta = tmp_path / "prueba.csv"
    guardar_gastos(gastos, ruta)
    cargados = cargar_gastos(ruta)
    assert len(cargados) == 3
    assert cargados[0].descripcion == "Supermercado"


def test_archivo_inexistente_devuelve_lista_vacia(tmp_path):
    assert cargar_gastos(tmp_path / "no_existe.csv") == []


def test_fila_danada_se_saltea(tmp_path):
    ruta = tmp_path / "danado.csv"
    ruta.write_text("fecha,categoria,descripcion,monto\n"
                    "01/11/2026,Comida,Super,1000\n"
                    "99/99/9999,Comida,Error,abc\n", encoding="utf-8")
    assert len(cargar_gastos(ruta)) == 1
