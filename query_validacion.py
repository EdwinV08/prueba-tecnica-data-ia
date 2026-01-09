"""
Script de Diagnóstico Profundo - Encontrar la discrepancia
Ejecuta esto y comparte TODO el output
"""

import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("data/raw/datos.db")

print("=" * 80)
print("DIAGNÓSTICO COMPLETO - CÁLCULO DE INGRESOS")
print("=" * 80)

conn = sqlite3.connect(str(DB_PATH))

# 1. Tu query ORIGINAL (la que da los valores correctos)
print("\n1️⃣ TU QUERY ORIGINAL (VALORES CORRECTOS):")
print("-" * 80)
query_correcta = """
SELECT 
    strftime('%Y', FechaFactura) AS Año,
    COUNT(DISTINCT Factura) AS NumeroFacturas,
    SUM(Cantidad * Precio) AS IngresoTotal
FROM ventas
GROUP BY strftime('%Y', FechaFactura)
ORDER BY Año
"""

df_correcta = pd.read_sql_query(query_correcta, conn)
print(df_correcta.to_string(index=False))
print(f"\n✅ TOTAL CORRECTO: ${df_correcta['IngresoTotal'].sum():,.2f}")

# 2. Verificar si existe una columna IngresoTotal o similar
print("\n\n2️⃣ ESTRUCTURA DE LA TABLA:")
print("-" * 80)
cursor = conn.cursor()
cursor.execute("PRAGMA table_info(ventas)")
columnas = cursor.fetchall()
print("Columnas en la tabla 'ventas':")
for col in columnas:
    print(f"  {col[0]:2d}. {col[1]:20s} - Tipo: {col[2]}")

# 3. Verificar tipos de datos con ejemplos
print("\n\n3️⃣ EJEMPLOS DE DATOS (primeras 5 filas):")
print("-" * 80)
query_sample = """
SELECT 
    Factura,
    CodigoStock,
    Cantidad,
    Precio,
    (Cantidad * Precio) AS IngresoCalculado,
    FechaFactura,
    Pais
FROM ventas
LIMIT 5
"""
df_sample = pd.read_sql_query(query_sample, conn)
print(df_sample.to_string(index=False))

# 4. Verificar si hay diferencias con diferentes métodos de extracción de año
print("\n\n4️⃣ COMPARACIÓN MÉTODOS DE EXTRACCIÓN DE AÑO:")
print("-" * 80)

query_metodo1 = """
SELECT 
    strftime('%Y', FechaFactura) AS Año,
    SUM(Cantidad * Precio) AS Ingreso
FROM ventas
GROUP BY strftime('%Y', FechaFactura)
ORDER BY Año
"""

query_metodo2 = """
SELECT 
    CAST(strftime('%Y', FechaFactura) AS INTEGER) AS Año,
    SUM(Cantidad * Precio) AS Ingreso
FROM ventas
GROUP BY CAST(strftime('%Y', FechaFactura) AS INTEGER)
ORDER BY Año
"""

df_m1 = pd.read_sql_query(query_metodo1, conn)
df_m2 = pd.read_sql_query(query_metodo2, conn)

print("Método 1 - strftime('%Y', ...):")
print(df_m1.to_string(index=False))
print(f"Total: ${df_m1['Ingreso'].sum():,.2f}")

print("\nMétodo 2 - CAST(strftime('%Y', ...) AS INTEGER):")
print(df_m2.to_string(index=False))
print(f"Total: ${df_m2['Ingreso'].sum():,.2f}")

# 5. Verificar si hay registros nulos o problemáticos
print("\n\n5️⃣ VERIFICACIÓN DE DATOS PROBLEMÁTICOS:")
print("-" * 80)

query_problemas = """
SELECT 
    'Registros totales' AS Categoria,
    COUNT(*) AS Cantidad
FROM ventas
UNION ALL
SELECT 
    'Cantidad NULL',
    COUNT(*)
FROM ventas
WHERE Cantidad IS NULL
UNION ALL
SELECT 
    'Precio NULL',
    COUNT(*)
FROM ventas
WHERE Precio IS NULL
UNION ALL
SELECT 
    'FechaFactura NULL',
    COUNT(*)
FROM ventas
WHERE FechaFactura IS NULL
UNION ALL
SELECT 
    'Cantidad = 0',
    COUNT(*)
FROM ventas
WHERE Cantidad = 0
UNION ALL
SELECT 
    'Cantidad < 0 (devoluciones)',
    COUNT(*)
FROM ventas
WHERE Cantidad < 0
"""

df_problemas = pd.read_sql_query(query_problemas, conn)
print(df_problemas.to_string(index=False))

# 6. Verificar cómo Pandas interpreta los datos
print("\n\n6️⃣ CÁLCULO CON PANDAS (simulando el Dashboard):")
print("-" * 80)

# Cargar TODOS los datos sin filtros
query_all = """
SELECT 
    Factura,
    CodigoStock,
    Descripcion,
    Cantidad,
    FechaFactura,
    Precio,
    IDCliente,
    Pais,
    (Cantidad * Precio) AS Ingreso
FROM ventas
"""

df_pandas = pd.read_sql_query(query_all, conn)
df_pandas["FechaFactura"] = pd.to_datetime(df_pandas["FechaFactura"])
df_pandas["Año"] = df_pandas["FechaFactura"].dt.year

# Agrupar por año
df_pandas_agrupado = df_pandas.groupby("Año", as_index=False).agg({
    "Ingreso": "sum",
    "Factura": "nunique"
}).rename(columns={"Factura": "NumeroFacturas"})

print("Resultado con Pandas:")
print(df_pandas_agrupado.to_string(index=False))
print(f"\n✅ TOTAL PANDAS: ${df_pandas_agrupado['Ingreso'].sum():,.2f}")

# 7. Comparación final
print("\n\n7️⃣ COMPARACIÓN FINAL:")
print("=" * 80)

print(f"{'Año':<10} {'Query SQL':>20} {'Pandas':>20} {'Diferencia':>20}")
print("-" * 80)

for idx, row in df_correcta.iterrows():
    año = int(row['Año'])
    ingreso_sql = row['IngresoTotal']
    
    pandas_row = df_pandas_agrupado[df_pandas_agrupado['Año'] == año]
    if not pandas_row.empty:
        ingreso_pandas = pandas_row['Ingreso'].iloc[0]
        diferencia = ingreso_pandas - ingreso_sql
        
        print(f"{año:<10} ${ingreso_sql:>18,.2f} ${ingreso_pandas:>18,.2f} ${diferencia:>18,.2f}")

# 8. Verificar si el problema está en el formato de fecha
print("\n\n8️⃣ ANÁLISIS DE FORMATOS DE FECHA:")
print("-" * 80)

query_fechas = """
SELECT 
    FechaFactura,
    typeof(FechaFactura) AS TipoDato,
    strftime('%Y', FechaFactura) AS AñoExtraido
FROM ventas
LIMIT 10
"""

df_fechas = pd.read_sql_query(query_fechas, conn)
print(df_fechas.to_string(index=False))

# 9. Resumen final
print("\n\n" + "=" * 80)
print("RESUMEN DEL DIAGNÓSTICO")
print("=" * 80)

total_sql = df_correcta['IngresoTotal'].sum()
total_pandas = df_pandas_agrupado['Ingreso'].sum()
diferencia_total = total_pandas - total_sql

print(f"\n📊 TOTALES:")
print(f"   Query SQL directa:  ${total_sql:,.2f}")
print(f"   Procesado con Pandas: ${total_pandas:,.2f}")
print(f"   Diferencia: ${diferencia_total:,.2f}")

if abs(diferencia_total) < 0.01:
    print("\n✅ LOS VALORES COINCIDEN - El dashboard debería mostrar los valores correctos")
else:
    print(f"\n❌ HAY UNA DIFERENCIA DE ${abs(diferencia_total):,.2f}")
    print("\n🔍 Posibles causas:")
    print("   1. Problema en la conversión de fechas")
    print("   2. Filtros aplicados incorrectamente")
    print("   3. Precisión numérica (Cantidad o Precio)")
    print("   4. Registros con valores NULL")

conn.close()

print("\n" + "=" * 80)
print("FIN DEL DIAGNÓSTICO")
print("=" * 80)