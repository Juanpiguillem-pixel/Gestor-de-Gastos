# 💰 Gestor de gastos por consola

Aplicación de línea de comandos en **Python** para registrar gastos personales, consultarlos y analizarlos por categoría y por mes. Los datos se guardan en un archivo **CSV**, así que no se pierden al cerrar el programa.

Este es mi primer proyecto de portfolio. Lo hice para practicar los fundamentos de Python que después aplico en análisis de datos: estructuras de datos, funciones, programación orientada a objetos, manejo de archivos, validación con expresiones regulares y tests automáticos.

## Funcionalidades

- **Agregar gastos** con fecha, categoría, descripción y monto.
- **Validación de los datos ingresados:**
  - Fecha con formato `dd/mm/aaaa`, validada con **regex** y además verificada en el calendario (rechaza fechas inexistentes como `31/02/2026`).
  - Monto numérico y positivo, que acepta coma o punto decimal (`1500,50` o `1500.50`).
  - Campos de texto obligatorios; las categorías se normalizan (`" comida "` → `"Comida"`).
- **Ver todos los gastos** en una tabla ordenada por fecha, con el total.
- **Total por categoría**, con porcentaje y un gráfico de barras en la consola.
- **Estadísticas:** total, promedio, mediana, gasto más grande y evolución por mes.
- **Guardado automático** en `gastos.csv` después de cada gasto nuevo.
- **Tolerancia a errores:** si el CSV tiene una fila dañada, la saltea y avisa, sin cortar el programa.

## Demo

```text
=== GESTOR DE GASTOS ===
Se cargaron 15 gastos de gastos.csv

1) Agregar gasto  2) Ver gastos  3) Total por categoría  4) Estadísticas  5) Salir
Elegí una opción: 3

--- Total por categoría ---
Vivienda         $ 700.000,00   63.8%  ████████████████
Comida           $ 181.750,50   16.6%  ████
Servicios         $ 49.980,00    4.6%  █
Ocio              $ 47.500,00    4.3%  █
Educación         $ 45.000,00    4.1%  █
Salud             $ 42.300,00    3.9%  █
Transporte        $ 30.000,00    2.7%  █
```

```text
--- Nuevo gasto ---
Fecha (dd/mm/aaaa): 31/02/2026
  ✗ La fecha 31/02/2026 no existe en el calendario. Probá de nuevo.
Fecha (dd/mm/aaaa): 02/12/2026
Categoría (ej: Comida, Transporte): comida
Descripción: Kiosco
Monto: abc
  ✗ El monto debe ser un número (ej: 1500 o 1500,50). Probá de nuevo.
Monto: 4500,50
  ✓ Gasto guardado: Kiosco por $ 4.500,50
```

## Cómo usarlo

Requiere **Python 3.8 o superior**. No necesita librerías externas.

```bash
git clone https://github.com/TU-USUARIO/gestor-gastos.git
cd gestor-gastos
python gestor.py
```

Para probarlo con datos de ejemplo, copiá el archivo de ejemplo como `gastos.csv` antes de ejecutar:

```bash
cp gastos_ejemplo.csv gastos.csv      # en Windows: copy gastos_ejemplo.csv gastos.csv
python gestor.py
```

## Tests

El proyecto incluye 21 tests automáticos con **pytest**, que verifican las validaciones, los cálculos y la lectura y escritura del CSV (incluido el caso de un archivo dañado).

```bash
pip install -r requirements.txt
pytest
```

## Estructura del proyecto

```text
gestor-gastos/
├── gasto.py              # Clase Gasto y funciones de validación
├── gestor.py             # Menú, cálculos y lectura/escritura del CSV
├── test_gestor.py        # Tests automáticos
├── gastos_ejemplo.csv    # Datos de ejemplo
├── requirements.txt
└── README.md
```

El código está separado en dos módulos: `gasto.py` define **qué es** un gasto válido y `gestor.py` define **qué se hace** con los gastos. Además, las funciones de cálculo no imprimen nada, sino que devuelven resultados: así se pueden testear y reutilizar.

## Conceptos aplicados

| Concepto | Dónde |
|---|---|
| Programación orientada a objetos | Clase `Gasto`, con validación en el constructor |
| Expresiones regulares | Validación del formato de fecha (`re.fullmatch`) |
| Manejo de archivos CSV | `csv.DictReader` y `csv.DictWriter` |
| Manejo de errores | `try/except` y `raise ValueError` |
| Diccionarios para agrupar | Totales por categoría y por mes |
| Funciones como datos | Menú con un diccionario de funciones; validadores pasados como parámetro |
| Tests automáticos | `pytest`, con fixtures y tests parametrizados |

## Próximas mejoras

- Editar y eliminar gastos.
- Filtrar por rango de fechas o por categoría.
- Exportar un reporte con gráficos usando Pandas y Matplotlib.
- Presupuesto mensual por categoría, con alertas cuando se supera.

## Autor

**Gastón** · Ingeniero Biomédico, en formación como Data Analyst
[LinkedIn](https://www.linkedin.com/in/TU-PERFIL) · [GitHub](https://github.com/TU-USUARIO)
