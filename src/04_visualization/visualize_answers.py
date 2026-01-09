"""
visualize_answers.py
Autor: Edwin Bernardo Villa Sánchez
Proyecto: Prueba Técnica Ingeniería de Datos e IA

Descripción:
Generación de visualizaciones analíticas usando Plotly
a partir de la base de datos SQLite (datos.db).

Las visualizaciones justifican los resultados obtenidos
en sql_answers.py y están diseñadas para socialización técnica.
"""

import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# CONFIGURACIÓN
# =========================================================
DB_PATH = Path("data/raw/datos.db")
OUTPUT_DIR = Path("outputs/visualizations")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# CONEXIÓN
# =========================================================
conn = sqlite3.connect(DB_PATH)

# =========================================================
# 1. INGRESOS TOTALES POR AÑO
# =========================================================
df_ingresos_anio = pd.read_sql("""
SELECT 
    strftime('%Y', FechaFactura) AS Año,
    COUNT(DISTINCT Factura) AS NumeroFacturas,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal
FROM ventas
WHERE Cantidad > 0
GROUP BY Año
ORDER BY Año;
""", conn)

fig = px.bar(
    df_ingresos_anio,
    x="Año",
    y="IngresoTotal",
    text_auto=".2s",
    title="Ingreso Total por Año"
)

fig.write_html(OUTPUT_DIR / "01_ingresos_por_anio.html")

# =========================================================
# 2. EVOLUCIÓN MENSUAL DEL INGRESO
# =========================================================
df_ingreso_mensual = pd.read_sql("""
SELECT 
    strftime('%Y-%m', FechaFactura) AS AñoMes,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal
FROM ventas
WHERE Cantidad > 0
GROUP BY AñoMes
ORDER BY AñoMes;
""", conn)

fig = px.line(
    df_ingreso_mensual,
    x="AñoMes",
    y="IngresoTotal",
    markers=True,
    title="Evolución Mensual del Ingreso"
)

fig.write_html(OUTPUT_DIR / "02_ingresos_mensuales.html")

# =========================================================
# 3. CLIENTES MÁS VALIOSOS (AGRUPADO POR PAÍS)
# =========================================================
df_clientes_pais = pd.read_sql("""
SELECT
    Pais,
    COUNT(DISTINCT Factura) AS NumeroFacturas,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal
FROM ventas
WHERE Cantidad > 0
GROUP BY Pais
ORDER BY IngresoTotal DESC
LIMIT 10;
""", conn)

fig = px.bar(
    df_clientes_pais,
    x="Pais",
    y="IngresoTotal",
    text_auto=".2s",
    title="Top 10 Países por Ingreso"
)

fig.add_scatter(
    x=df_clientes_pais["Pais"],
    y=df_clientes_pais["NumeroFacturas"],
    mode="lines+markers",
    name="Número de Facturas",
    yaxis="y2"
)

fig.update_layout(
    yaxis2=dict(
        title="Número de Facturas",
        overlaying="y",
        side="right"
    )
)

fig.write_html(OUTPUT_DIR / "03_clientes_mas_valiosos_por_pais.html")

# =========================================================
# 4. CRECIMIENTO INTERANUAL POR PAÍS (DOBLE EJE)
# =========================================================
df_yoy = pd.read_sql("""
WITH ingresos AS (
    SELECT
        Pais,
        strftime('%Y', FechaFactura) AS Año,
        SUM(Cantidad * Precio) AS Ingreso
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY Pais, Año
),
ranking AS (
    SELECT
        Pais,
        SUM(Ingreso) AS TotalIngreso
    FROM ingresos
    GROUP BY Pais
    ORDER BY TotalIngreso DESC
    LIMIT 10
),
yoy AS (
    SELECT
        a.Pais,
        a.Año,
        a.Ingreso AS IngresoActual,
        ROUND(((a.Ingreso - b.Ingreso) / b.Ingreso) * 100, 2) AS CrecimientoPorcentual
    FROM ingresos a
    JOIN ingresos b
        ON a.Pais = b.Pais
       AND CAST(a.Año AS INTEGER) = CAST(b.Año AS INTEGER) + 1
    WHERE a.Pais IN (SELECT Pais FROM ranking)
)
SELECT * FROM yoy;
""", conn)

fig = px.bar(
    df_yoy,
    x="Pais",
    y="IngresoActual",
    color="Año",
    barmode="group",
    title="Crecimiento Interanual por País (Top 10)"
)

fig.add_scatter(
    x=df_yoy["Pais"],
    y=df_yoy["CrecimientoPorcentual"],
    mode="lines+markers",
    name="Crecimiento %",
    yaxis="y2"
)

fig.update_layout(
    yaxis2=dict(
        title="Crecimiento (%)",
        overlaying="y",
        side="right"
    )
)

fig.write_html(OUTPUT_DIR / "04_crecimiento_interanual_doble_eje.html")

# =========================================================
# 5. DEVOLUCIONES – TOP 10 PAÍSES
# =========================================================
df_devoluciones = pd.read_sql("""
SELECT
    Pais,
    COUNT(*) AS LineasDevueltas,
    ROUND(SUM(Cantidad * Precio), 2) AS ImpactoIngreso
FROM ventas
WHERE Cantidad < 0
GROUP BY Pais
ORDER BY ImpactoIngreso
LIMIT 10;
""", conn)

fig = px.bar(
    df_devoluciones,
    x="Pais",
    y="ImpactoIngreso",
    text_auto=".2s",
    title="Top 10 Países con Mayor Impacto por Devoluciones"
)

fig.write_html(OUTPUT_DIR / "05_devoluciones_por_pais.html")

# =========================================================
# 6. SEGMENTACIÓN RFM
# =========================================================
df_rfm = pd.read_sql("""
WITH FechaReferencia AS (
    SELECT MAX(DATE(FechaFactura)) AS FechaMaxima
    FROM ventas
),
Metricas AS (
    SELECT
        IDCliente,
        JULIANDAY((SELECT FechaMaxima FROM FechaReferencia)) - JULIANDAY(MAX(DATE(FechaFactura))) AS Recency,
        COUNT(DISTINCT Factura) AS Frequency,
        SUM(Cantidad * Precio) AS Monetary
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY IDCliente
),
Segmentos AS (
    SELECT *,
        CASE
            WHEN Monetary >= 10000 AND Frequency >= 10 THEN 'Champions'
            WHEN Frequency >= 5 THEN 'Clientes Leales'
            WHEN Recency <= 30 THEN 'Clientes Recientes'
            ELSE 'Otros'
        END AS Segmento
    FROM Metricas
)
SELECT Segmento, COUNT(*) AS NumeroClientes, ROUND(SUM(Monetary),2) AS IngresoTotal
FROM Segmentos
GROUP BY Segmento;
""", conn)

fig = px.pie(
    df_rfm,
    names="Segmento",
    values="IngresoTotal",
    title="Segmentación RFM por Ingreso"
)

fig.write_html(OUTPUT_DIR / "06_segmentacion_rfm.html")

# =========================================================
# 7. PRODUCTOS ALTAMENTE ESTACIONALES
# =========================================================
df_estacionales = pd.read_sql("""
WITH VentasMensuales AS (
    SELECT
        CodigoStock,
        Descripcion,
        strftime('%m', FechaFactura) AS Mes,
        SUM(Cantidad) AS UnidadesVendidas
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY CodigoStock, Descripcion, Mes
),
Stats AS (
    SELECT
        CodigoStock,
        Descripcion,
        AVG(UnidadesVendidas) AS Media,
        SQRT(AVG(UnidadesVendidas * UnidadesVendidas) -
             AVG(UnidadesVendidas) * AVG(UnidadesVendidas)) AS Desviacion
    FROM VentasMensuales
    GROUP BY CodigoStock, Descripcion
)
SELECT
    Descripcion,
    ROUND((Desviacion / Media) * 100, 2) AS CoeficienteVariacion
FROM Stats
ORDER BY CoeficienteVariacion DESC
LIMIT 10;
""", conn)

fig = px.bar(
    df_estacionales,
    x="Descripcion",
    y="CoeficienteVariacion",
    title="Top 10 Productos Altamente Estacionales"
)

fig.write_html(OUTPUT_DIR / "07_productos_estacionales.html")

# =========================================================
# CIERRE
# =========================================================
conn.close()
print("✔ Visualizaciones generadas correctamente en outputs/visualizations/")


