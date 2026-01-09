"""
Limpieza y preparación del dataset para análisis.

Objetivo:
- Aplicar reglas explícitas de limpieza
- Preparar variables analíticas
- Exportar dataset limpio para Power BI y análisis SQL
"""

import sqlite3
import pandas as pd
from pathlib import Path

# ------------------------------------------------------------------
# 1. Rutas
# ------------------------------------------------------------------

DB_PATH = Path("data/raw/datos.db")
OUTPUT_PATH = Path("data/processed/datos_limpios.csv")

# ------------------------------------------------------------------
# 2. Conexión a SQLite
# ------------------------------------------------------------------

conn = sqlite3.connect(DB_PATH)

# Identificar tabla
table_name = pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
).iloc[0, 0]

# ------------------------------------------------------------------
# 3. Carga completa del dataset
# ------------------------------------------------------------------

df = pd.read_sql(f"SELECT * FROM {table_name};", conn)

# ------------------------------------------------------------------
# 4. Limpieza de datos
# ------------------------------------------------------------------

# Conversión de fecha
df["FechaFactura"] = pd.to_datetime(df["FechaFactura"], errors="coerce")

# Eliminación de precios inválidos
df = df[df["Precio"] > 0]

# Creación de ingreso
df["Ingreso"] = df["Cantidad"] * df["Precio"]

# Variables temporales
df["Año"] = df["FechaFactura"].dt.year
df["Mes"] = df["FechaFactura"].dt.month

# ------------------------------------------------------------------
# 5. Exportación
# ------------------------------------------------------------------

df.to_csv(OUTPUT_PATH, index=False)

conn.close()

print("Dataset limpio generado en:", OUTPUT_PATH)
