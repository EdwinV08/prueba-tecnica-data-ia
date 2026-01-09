"""
sql_answers.py
Autor: Edwin Bernardo Villa Sánchez
Proyecto: Prueba Técnica Ingeniería de Datos e IA

Descripción:
Ejecución de consultas SQL sobre la base de datos SQLite (datos.db)
para responder las preguntas del módulo de Ingeniería de Datos.

Los resultados numéricos se utilizan como insumo para:
- Análisis interpretativo (documento externo)
- Visualización posterior en Power BI
"""

import sqlite3
import pandas as pd

DB_PATH = "data/raw/datos.db"


def run_query(query: str, title: str) -> pd.DataFrame:
    """
    Ejecuta un query SQL y devuelve el resultado como DataFrame.
    Imprime una vista previa para validación rápida.
    """
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(query, conn)

    print("\n" + "=" * 100)
    print(title)
    print(df.head(10))
    print("=" * 100)

    return df


# =========================================================
# PREGUNTA 1
# Ingreso total y número de facturas por año
# =========================================================
query_1 = """
SELECT 
    strftime('%Y', FechaFactura) AS Año,
    COUNT(DISTINCT Factura) AS NumeroFacturas,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal
FROM ventas
WHERE Cantidad > 0
GROUP BY strftime('%Y', FechaFactura)
ORDER BY Año;
"""
"""
Análisis:
Permite evaluar el desempeño anual del negocio en términos
de volumen transaccional y generación de ingresos.
"""
df_q1 = run_query(query_1, "Pregunta 1: Ingreso total y número de facturas por año")


# =========================================================
# PREGUNTA 2
# Top 10 productos por ingreso total (2009–2011)
# =========================================================
query_2 = """
SELECT 
    CodigoStock,
    Descripcion,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal,
    SUM(Cantidad) AS UnidadesVendidas
FROM ventas
WHERE 
    Cantidad > 0 
    AND strftime('%Y', FechaFactura) BETWEEN '2009' AND '2011'
GROUP BY CodigoStock, Descripcion
ORDER BY IngresoTotal DESC
LIMIT 10;
"""
"""
Análisis:
Identifica los productos con mayor contribución al ingreso
en el periodo de análisis.
"""
df_q2 = run_query(query_2, "Pregunta 2: Top 10 productos por ingreso (2009–2011)")


# =========================================================
# PREGUNTA 3
# Evolución mensual del ingreso
# =========================================================
query_3 = """
SELECT 
    strftime('%Y', FechaFactura) AS Año,
    strftime('%m', FechaFactura) AS Mes,
    strftime('%Y-%m', FechaFactura) AS AñoMes,
    COUNT(DISTINCT Factura) AS NumFacturas,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal
FROM ventas
WHERE Cantidad > 0
GROUP BY strftime('%Y-%m', FechaFactura)
ORDER BY AñoMes;
"""
"""
Análisis:
Permite detectar tendencias, estacionalidad y ciclos
de crecimiento o decrecimiento mensual.
"""
df_q3 = run_query(query_3, "Pregunta 3: Evolución mensual del ingreso")


# =========================================================
# PREGUNTA 4
# Valor promedio por factura y dispersión
# =========================================================
query_4_main = """
SELECT 
    ROUND(AVG(TotalFactura), 2) AS ValorPromedioFactura,
    ROUND(MIN(TotalFactura), 2) AS ValorMinimo,
    ROUND(MAX(TotalFactura), 2) AS ValorMaximo,
    ROUND(AVG(TotalFactura) - MIN(TotalFactura), 2) AS RangoInferior,
    ROUND(MAX(TotalFactura) - AVG(TotalFactura), 2) AS RangoSuperior,
    COUNT(*) AS TotalFacturas
FROM (
    SELECT 
        Factura,
        SUM(Cantidad * Precio) AS TotalFactura
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY Factura
) AS FacturasTotales;
"""

query_4_dist = """
SELECT 
    CASE 
        WHEN TotalFactura < 100 THEN '0-100'
        WHEN TotalFactura < 500 THEN '100-500'
        WHEN TotalFactura < 1000 THEN '500-1000'
        WHEN TotalFactura < 5000 THEN '1000-5000'
        ELSE '5000+'
    END AS RangoValor,
    COUNT(*) AS CantidadFacturas,
    ROUND(AVG(TotalFactura), 2) AS PromedioRango
FROM (
    SELECT 
        Factura,
        SUM(Cantidad * Precio) AS TotalFactura
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY Factura
)
GROUP BY RangoValor
ORDER BY 
    CASE RangoValor
        WHEN '0-100' THEN 1
        WHEN '100-500' THEN 2
        WHEN '500-1000' THEN 3
        WHEN '1000-5000' THEN 4
        ELSE 5
    END;
"""
"""
Análisis:
Evalúa la dispersión del valor de las facturas y
la concentración del ingreso en distintos rangos.
"""
df_q4_main = run_query(query_4_main, "Pregunta 4: Estadísticas por factura")
df_q4_dist = run_query(query_4_dist, "Pregunta 4: Distribución de valores de factura")


# =========================================================
# PREGUNTA 5
# Clientes más valiosos
# =========================================================
query_5 = """
SELECT 
    IDCliente,
    Pais,
    COUNT(DISTINCT Factura) AS NumeroFacturas,
    ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal,
    ROUND(AVG(Cantidad * Precio), 2) AS ValorPromedioLinea,
    ROUND(SUM(Cantidad * Precio) / COUNT(DISTINCT Factura), 2) AS ValorPromedioFactura
FROM ventas
WHERE Cantidad > 0
GROUP BY IDCliente, Pais
ORDER BY IngresoTotal DESC
LIMIT 20;
"""
"""
Análisis:
Identifica clientes estratégicos según volumen,
frecuencia y valor económico.
"""
df_q5 = run_query(query_5, "Pregunta 5: Clientes más valiosos")


# =========================================================
# PREGUNTA 6
# Crecimiento interanual por país
# =========================================================
query_6 = """
WITH IngresoPorPaisAño AS (
    SELECT 
        Pais,
        strftime('%Y', FechaFactura) AS Año,
        ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY Pais, strftime('%Y', FechaFactura)
)
SELECT 
    a.Pais,
    a.Año AS AñoActual,
    a.IngresoTotal AS IngresoActual,
    b.Año AS AñoAnterior,
    b.IngresoTotal AS IngresoAnterior,
    ROUND(a.IngresoTotal - b.IngresoTotal, 2) AS DiferenciaAbsoluta,
    ROUND(((a.IngresoTotal - b.IngresoTotal) / b.IngresoTotal) * 100, 2) AS CrecimientoPorcentual
FROM IngresoPorPaisAño a
LEFT JOIN IngresoPorPaisAño b 
    ON a.Pais = b.Pais 
    AND CAST(a.Año AS INTEGER) = CAST(b.Año AS INTEGER) + 1
WHERE b.IngresoTotal IS NOT NULL
ORDER BY a.Pais, a.Año;
"""
"""
Análisis:
Permite evaluar expansión o contracción del negocio
por país en términos interanuales.
"""
df_q6 = run_query(query_6, "Pregunta 6: Crecimiento interanual por país")


# =========================================================
# PREGUNTA 7
# Devoluciones por país
# =========================================================
query_7 = """
SELECT 
    Pais,
    COUNT(*) AS LineasDevueltas,
    SUM(Cantidad * Precio) AS ImpactoIngreso
FROM ventas
WHERE Cantidad < 0
GROUP BY Pais
ORDER BY ImpactoIngreso;
"""
"""
Análisis:
Mide el impacto financiero de devoluciones
y posibles problemas operativos o logísticos.
"""
df_q7 = run_query(query_7, "Pregunta 7: Devoluciones por país")


# =========================================================
# PREGUNTA 8
# Productos con variación de precio
# =========================================================
query_8 = """
SELECT 
    CodigoStock,
    Descripcion,
    COUNT(DISTINCT Precio) AS NumeroPrecios,
    ROUND(MIN(Precio), 2) AS PrecioMinimo,
    ROUND(MAX(Precio), 2) AS PrecioMaximo,
    ROUND(AVG(Precio), 2) AS PrecioPromedio,
    ROUND(MAX(Precio) - MIN(Precio), 2) AS VariacionAbsoluta,
    ROUND(((MAX(Precio) - MIN(Precio)) / MIN(Precio)) * 100, 2) AS VariacionPorcentual,
    COUNT(*) AS TransaccionesTotales
FROM ventas
WHERE Cantidad > 0
GROUP BY CodigoStock, Descripcion
HAVING COUNT(DISTINCT Precio) > 1
ORDER BY VariacionPorcentual DESC
LIMIT 50;
"""
"""
Análisis:
Detecta productos con cambios significativos de precio,
útil para análisis de pricing y elasticidad.
"""
df_q8 = run_query(query_8, "Pregunta 8: Productos con variación de precio")


# =========================================================
# PREGUNTA 9
# Frecuencia de compra por cliente
# =========================================================
query_9 = """
WITH FechasCompra AS (
    SELECT DISTINCT
        IDCliente,
        DATE(FechaFactura) AS FechaCompra
    FROM ventas
    WHERE Cantidad > 0
),
DiasEntreCompras AS (
    SELECT 
        a.IDCliente,
        a.FechaCompra AS FechaActual,
        b.FechaCompra AS FechaAnterior,
        JULIANDAY(a.FechaCompra) - JULIANDAY(b.FechaCompra) AS DiasEntre
    FROM FechasCompra a
    INNER JOIN FechasCompra b 
        ON a.IDCliente = b.IDCliente 
        AND a.FechaCompra > b.FechaCompra
)
SELECT 
    IDCliente,
    COUNT(*) AS NumeroIntervalos,
    ROUND(AVG(DiasEntre), 2) AS PromedioDiasEntreCompras,
    ROUND(MIN(DiasEntre), 2) AS MinimoDias,
    ROUND(MAX(DiasEntre), 2) AS MaximoDias
FROM DiasEntreCompras
GROUP BY IDCliente
HAVING COUNT(*) >= 1
ORDER BY PromedioDiasEntreCompras ASC
LIMIT 100;
"""
"""
Análisis:
Evalúa la recurrencia de compra y fidelidad del cliente.
"""
df_q9 = run_query(query_9, "Pregunta 9: Frecuencia de compra por cliente")


# =========================================================
# PREGUNTA 10
# Estacionalidad por producto
# =========================================================
query_10 = """
WITH VentasPorProductoMes AS (
    SELECT 
        CodigoStock,
        Descripcion,
        strftime('%m', FechaFactura) AS Mes,
        CASE strftime('%m', FechaFactura)
            WHEN '01' THEN 'Enero'
            WHEN '02' THEN 'Febrero'
            WHEN '03' THEN 'Marzo'
            WHEN '04' THEN 'Abril'
            WHEN '05' THEN 'Mayo'
            WHEN '06' THEN 'Junio'
            WHEN '07' THEN 'Julio'
            WHEN '08' THEN 'Agosto'
            WHEN '09' THEN 'Septiembre'
            WHEN '10' THEN 'Octubre'
            WHEN '11' THEN 'Noviembre'
            WHEN '12' THEN 'Diciembre'
        END AS NombreMes,
        SUM(Cantidad) AS UnidadesVendidas,
        ROUND(SUM(Cantidad * Precio), 2) AS IngresoMes
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY CodigoStock, Descripcion, strftime('%m', FechaFactura)
),
RankingMeses AS (
    SELECT 
        CodigoStock,
        Descripcion,
        Mes,
        NombreMes,
        UnidadesVendidas,
        IngresoMes,
        ROW_NUMBER() OVER (PARTITION BY CodigoStock ORDER BY IngresoMes DESC) AS Ranking
    FROM VentasPorProductoMes
)
SELECT 
    CodigoStock,
    Descripcion,
    NombreMes AS MesMayorVenta,
    UnidadesVendidas,
    IngresoMes
FROM RankingMeses
WHERE Ranking = 1
ORDER BY IngresoMes DESC
LIMIT 100;
"""
"""
Análisis:
Identifica el mes de mayor desempeño por producto,
clave para planificación de demanda.
"""
df_q10 = run_query(query_10, "Pregunta 10: Estacionalidad por producto")



# =========================================================
# PREGUNTA 12
# Segmentación RFM (Recency, Frequency, Monetary)
# =========================================================
query_12 = """
WITH FechaReferencia AS (
    SELECT MAX(DATE(FechaFactura)) AS FechaMaxima
    FROM ventas
),
MetricasRFM AS (
    SELECT 
        v.IDCliente,
        v.Pais,
        JULIANDAY((SELECT FechaMaxima FROM FechaReferencia)) - JULIANDAY(MAX(DATE(v.FechaFactura))) AS Recency,
        COUNT(DISTINCT v.Factura) AS Frequency,
        ROUND(SUM(v.Cantidad * v.Precio), 2) AS Monetary
    FROM ventas v
    WHERE v.Cantidad > 0
    GROUP BY v.IDCliente, v.Pais
),
ScoresRFM AS (
    SELECT 
        IDCliente,
        Pais,
        Recency,
        Frequency,
        Monetary,
        CASE 
            WHEN Recency <= (SELECT Recency FROM MetricasRFM ORDER BY Recency LIMIT 1 OFFSET (SELECT COUNT(*) * 20 / 100 FROM MetricasRFM)) THEN 5
            WHEN Recency <= (SELECT Recency FROM MetricasRFM ORDER BY Recency LIMIT 1 OFFSET (SELECT COUNT(*) * 40 / 100 FROM MetricasRFM)) THEN 4
            WHEN Recency <= (SELECT Recency FROM MetricasRFM ORDER BY Recency LIMIT 1 OFFSET (SELECT COUNT(*) * 60 / 100 FROM MetricasRFM)) THEN 3
            WHEN Recency <= (SELECT Recency FROM MetricasRFM ORDER BY Recency LIMIT 1 OFFSET (SELECT COUNT(*) * 80 / 100 FROM MetricasRFM)) THEN 2
            ELSE 1
        END AS R_Score,
        CASE 
            WHEN Frequency >= (SELECT Frequency FROM MetricasRFM ORDER BY Frequency DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 20 / 100 FROM MetricasRFM)) THEN 5
            WHEN Frequency >= (SELECT Frequency FROM MetricasRFM ORDER BY Frequency DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 40 / 100 FROM MetricasRFM)) THEN 4
            WHEN Frequency >= (SELECT Frequency FROM MetricasRFM ORDER BY Frequency DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 60 / 100 FROM MetricasRFM)) THEN 3
            WHEN Frequency >= (SELECT Frequency FROM MetricasRFM ORDER BY Frequency DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 80 / 100 FROM MetricasRFM)) THEN 2
            ELSE 1
        END AS F_Score,
        CASE 
            WHEN Monetary >= (SELECT Monetary FROM MetricasRFM ORDER BY Monetary DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 20 / 100 FROM MetricasRFM)) THEN 5
            WHEN Monetary >= (SELECT Monetary FROM MetricasRFM ORDER BY Monetary DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 40 / 100 FROM MetricasRFM)) THEN 4
            WHEN Monetary >= (SELECT Monetary FROM MetricasRFM ORDER BY Monetary DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 60 / 100 FROM MetricasRFM)) THEN 3
            WHEN Monetary >= (SELECT Monetary FROM MetricasRFM ORDER BY Monetary DESC LIMIT 1 OFFSET (SELECT COUNT(*) * 80 / 100 FROM MetricasRFM)) THEN 2
            ELSE 1
        END AS M_Score
    FROM MetricasRFM
),
SegmentosRFM AS (
    SELECT 
        *,
        (R_Score || F_Score || M_Score) AS RFM_Score,
        CASE 
            WHEN R_Score >= 4 AND F_Score >= 4 AND M_Score >= 4 THEN 'Champions'
            WHEN R_Score >= 3 AND F_Score >= 4 THEN 'Clientes Leales'
            WHEN R_Score >= 4 THEN 'Clientes Recientes'
            WHEN R_Score <= 2 AND F_Score >= 4 THEN 'En Riesgo'
            ELSE 'Otros'
        END AS Segmento_RFM
    FROM ScoresRFM
)
SELECT 
    Segmento_RFM,
    COUNT(*) AS NumeroClientes,
    ROUND(SUM(Monetary), 2) AS IngresoTotalSegmento,
    ROUND(AVG(Monetary), 2) AS MonetaryPromedio
FROM SegmentosRFM
GROUP BY Segmento_RFM
ORDER BY IngresoTotalSegmento DESC;
"""

"""
Análisis:
La segmentación RFM permite priorizar acciones comerciales,
retención y estrategias diferenciadas según valor del cliente.
"""
df_q12 = run_query(query_12, "Pregunta 12: Segmentación RFM")

# =========================================================
# PREGUNTA 16
# Ranking dinámico por país y mes
# =========================================================
query_16 = """
WITH VentasPorPaisMes AS (
    SELECT 
        strftime('%Y-%m', FechaFactura) AS AñoMes,
        Pais,
        COUNT(DISTINCT Factura) AS NumeroFacturas,
        SUM(Cantidad) AS UnidadesVendidas,
        ROUND(SUM(Cantidad * Precio), 2) AS IngresoTotal,
        COUNT(DISTINCT IDCliente) AS ClientesActivos
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY AñoMes, Pais
),
RankingMensual AS (
    SELECT 
        AñoMes,
        Pais,
        NumeroFacturas,
        UnidadesVendidas,
        IngresoTotal,
        ClientesActivos,
        ROW_NUMBER() OVER (PARTITION BY AñoMes ORDER BY IngresoTotal DESC) AS RankingPorIngreso,
        ROUND(IngresoTotal * 100.0 / SUM(IngresoTotal) OVER (PARTITION BY AñoMes), 2) AS PorcentajeDelTotal
    FROM VentasPorPaisMes
)
SELECT 
    AñoMes,
    RankingPorIngreso AS Posicion,
    Pais,
    IngresoTotal,
    NumeroFacturas,
    ClientesActivos,
    UnidadesVendidas,
    PorcentajeDelTotal,
    ROUND(IngresoTotal / NumeroFacturas, 2) AS TicketPromedio
FROM RankingMensual
WHERE RankingPorIngreso <= 10
ORDER BY AñoMes, RankingPorIngreso;
"""

"""
Análisis:
Permite identificar liderazgo comercial por país,
cambios en la dinámica geográfica y concentración de ingresos.
"""
df_q16 = run_query(query_16, "Pregunta 16: Ranking dinámico por país y mes")

# =========================
# PREGUNTA 17 (ESTACIONALIDAD AVANZADA)
# =========================
query_pregunta_17 = """
WITH VentasMensualesPorProducto AS (
    SELECT 
        CodigoStock,
        Descripcion,
        strftime('%m', FechaFactura) AS Mes,
        SUM(Cantidad) AS UnidadesVendidas
    FROM ventas
    WHERE Cantidad > 0
    GROUP BY CodigoStock, Descripcion, Mes
),
Estadisticas AS (
    SELECT 
        CodigoStock,
        Descripcion,
        AVG(UnidadesVendidas) AS Media,
        ROUND(SQRT(AVG(UnidadesVendidas * UnidadesVendidas) - 
                   AVG(UnidadesVendidas) * AVG(UnidadesVendidas)), 2) AS Desviacion
    FROM VentasMensualesPorProducto
    GROUP BY CodigoStock, Descripcion
)
SELECT 
    CodigoStock,
    Descripcion,
    Media,
    Desviacion,
    ROUND((Desviacion / NULLIF(Media, 0)) * 100, 2) AS CoeficienteVariacion
FROM Estadisticas
ORDER BY CoeficienteVariacion DESC;
"""

df_q17 = run_query(query_pregunta_17, "Pregunta 17: Identificación de productos estacionales")



print("\n✔ Todas las consultas se ejecutaron correctamente.")

import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("data/raw/datos.db")
OUTPUT_PATH = Path("data/processed")
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

df_rfm = pd.read_sql("""
WITH FechaReferencia AS (
    SELECT MAX(DATE(FechaFactura)) AS FechaMaxima
    FROM ventas
),
Metricas AS (
    SELECT
        IDCliente,
        JULIANDAY((SELECT FechaMaxima FROM FechaReferencia))
            - JULIANDAY(MAX(DATE(FechaFactura))) AS Recency,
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
SELECT
    Segmento,
    COUNT(*) AS NumeroClientes,
    ROUND(SUM(Monetary),2) AS IngresoTotal
FROM Segmentos
GROUP BY Segmento;
""", conn)

df_rfm.to_csv(OUTPUT_PATH / "rfm_summary.csv", index=False)

conn.close()

print("✔ rfm_summary.csv generado correctamente")
