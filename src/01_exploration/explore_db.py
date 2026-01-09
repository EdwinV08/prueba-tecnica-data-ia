"""
Exploración inicial de la base de datos SQLite.

Objetivo:
- Identificar tablas disponibles
- Entender estructura de columnas
- Validar tipos de datos
- Obtener métricas básicas de calidad de datos

Este script NO modifica la base de datos.
"""

import sqlite3
import pandas as pd
from pathlib import Path

# ------------------------------------------------------------------
# 1. Definición de rutas
# ------------------------------------------------------------------

DB_PATH = Path("data/raw/datos.db")

# Validación de existencia del archivo
if not DB_PATH.exists():
    raise FileNotFoundError("El archivo datos.db no existe en data/raw")

# ------------------------------------------------------------------
# 2. Conexión a la base de datos
# ------------------------------------------------------------------

conn = sqlite3.connect(DB_PATH)

# ------------------------------------------------------------------
# 3. Listado de tablas disponibles
# ------------------------------------------------------------------

query_tables = """
SELECT name
FROM sqlite_master
WHERE type='table';
"""

tables = pd.read_sql(query_tables, conn)
print("Tablas disponibles:")
print(tables)

# ------------------------------------------------------------------
# 4. Exploración de la tabla principal
# (asumimos una única tabla transaccional)
# ------------------------------------------------------------------

table_name = tables.loc[0, "name"]

query_schema = f"PRAGMA table_info({table_name});"
schema = pd.read_sql(query_schema, conn)

print("\nEstructura de la tabla:")
print(schema)

# ------------------------------------------------------------------
# 5. Carga de una muestra de datos
# ------------------------------------------------------------------

query_sample = f"""
SELECT *
FROM {table_name}
LIMIT 10;
"""

sample = pd.read_sql(query_sample, conn)
print("\nMuestra de datos:")
print(sample)

# ------------------------------------------------------------------
# 6. Métricas básicas de calidad
# ------------------------------------------------------------------

query_count = f"SELECT COUNT(*) AS total_rows FROM {table_name};"
total_rows = pd.read_sql(query_count, conn)

print("\nTotal de registros:")
print(total_rows)

# Valores nulos por columna
nulls = sample.isnull().sum()
print("\nValores nulos (muestra):")
print(nulls)

# ------------------------------------------------------------------
# 7. Cierre de conexión
# ------------------------------------------------------------------

conn.close()
