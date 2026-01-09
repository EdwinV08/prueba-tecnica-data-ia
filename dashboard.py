"""
Dashboard Interactivo - Prueba Técnica Ingeniería de Datos e IA
Autor: Edwin Bernardo Villa Sánchez
Fecha: Enero 2026

IMPORTANTE: Filtra Cantidad > 0 para excluir devoluciones (como en tu query original)
Calcula Ingreso como Cantidad * Precio
"""

import streamlit as st
import pandas as pd
import numpy as np
import sqlite3
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# =========================================================
# CONFIGURACIÓN GENERAL
# =========================================================
st.set_page_config(
    page_title="Dashboard Analítico | Prueba Técnica Data & IA",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# RUTAS
# =========================================================
DB_PATH = Path("data/raw/datos.db")
RFM_PATH = Path("data/processed/rfm_summary.csv")
PROCESSED_PATH = Path("data/processed")

# =========================================================
# ESTILOS CSS
# =========================================================
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1976D2;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .insight-box {
        background-color: #E3F2FD;
        padding: 1rem;
        border-left: 4px solid #1976D2;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #FFF3E0;
        padding: 1rem;
        border-left: 4px solid #F57C00;
        border-radius: 0.3rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# VERIFICACIÓN DE ARCHIVOS
# =========================================================
if not DB_PATH.exists():
    st.error(f"❌ No se encontró: {DB_PATH}")
    st.info(f"📂 Directorio actual: {Path.cwd()}")
    st.stop()

if not PROCESSED_PATH.exists():
    PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

# =========================================================
# FUNCIONES DE CARGA
# =========================================================
@st.cache_data
def load_data_from_db():
    """
    Carga datos desde SQLite.
    CLAVE: Filtra Cantidad > 0 para excluir devoluciones (ingreso real).
    Calcula Ingreso = Cantidad * Precio en la query SQL.
    """
    try:
        conn = sqlite3.connect(str(DB_PATH))
        
        # Verificar tabla
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        
        if 'ventas' not in tables:
            st.error(f"❌ Tabla 'ventas' no existe. Disponibles: {tables}")
            conn.close()
            st.stop()
        
        # Query CON filtro Cantidad > 0 (igual que tu query original)
        query = """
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
        WHERE Cantidad > 0
        """
        
        df_ventas = pd.read_sql_query(query, conn)
        conn.close()
        
        if df_ventas.empty:
            st.error("❌ Tabla vacía")
            st.stop()
        
        # Convertir fechas
        df_ventas["FechaFactura"] = pd.to_datetime(df_ventas["FechaFactura"])
        df_ventas["Año"] = df_ventas["FechaFactura"].dt.year
        df_ventas["Mes"] = df_ventas["FechaFactura"].dt.month
        df_ventas["AñoMes"] = df_ventas["FechaFactura"].dt.to_period("M").astype(str)
        
        return df_ventas
        
    except Exception as e:
        st.error(f"❌ Error: {e}")
        st.stop()

@st.cache_data
def load_rfm_data():
    if RFM_PATH.exists():
        try:
            return pd.read_csv(RFM_PATH)
        except:
            return None
    return None

@st.cache_data
def load_optional_datasets():
    datasets = {}
    estacional_path = PROCESSED_PATH / "productos_estacionales.csv"
    if estacional_path.exists():
        try:
            datasets["estacionales"] = pd.read_csv(estacional_path)
        except:
            pass
    return datasets

@st.cache_data
def load_devoluciones_data():
    """Carga datos de devoluciones por separado (Cantidad < 0)"""
    try:
        conn = sqlite3.connect(str(DB_PATH))
        query = """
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
        WHERE Cantidad < 0
        """
        df_dev = pd.read_sql_query(query, conn)
        conn.close()
        
        if not df_dev.empty:
            df_dev["FechaFactura"] = pd.to_datetime(df_dev["FechaFactura"])
            df_dev["Año"] = df_dev["FechaFactura"].dt.year
        
        return df_dev
    except:
        return pd.DataFrame()

# =========================================================
# CARGAR DATOS
# =========================================================
with st.spinner("📊 Cargando datos..."):
    df_ventas = load_data_from_db()
    df_devoluciones = load_devoluciones_data()
    df_rfm = load_rfm_data()
    optional_data = load_optional_datasets()
    df_productos_estacionales = optional_data.get("estacionales")

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.markdown("# 📊 **Dashboard Analítico**")
st.sidebar.markdown("---")

st.sidebar.markdown("### 🧭 Navegación")
section = st.sidebar.radio(
    "Selecciona una vista:",
    [
        "🏠 Overview General",
        "📈 Análisis Temporal",
        "🌍 Análisis Geográfico",
        "👥 Análisis de Clientes",
        "📦 Análisis de Productos",
        "🔄 Devoluciones",
        "🎯 Segmentación RFM"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🔍 Filtros")

años_disponibles = sorted(df_ventas["Año"].unique())
año_seleccionado = st.sidebar.multiselect(
    "Año(s):",
    options=años_disponibles,
    default=años_disponibles
)

paises_disponibles = sorted(df_ventas["Pais"].unique())
pais_seleccionado = st.sidebar.multiselect(
    "País(es):",
    options=paises_disponibles,
    default=paises_disponibles  # TODOS los países por defecto
)

# Aplicar filtros
df_filtered = df_ventas[
    (df_ventas["Año"].isin(año_seleccionado)) &
    (df_ventas["Pais"].isin(pais_seleccionado))
].copy()

# Advertencia si hay filtros aplicados
if len(año_seleccionado) < len(años_disponibles) or len(pais_seleccionado) < len(paises_disponibles):
    st.sidebar.warning("⚠️ FILTROS ACTIVOS - Los valores mostrados son parciales")

# Información
st.sidebar.markdown("---")
st.sidebar.markdown("### ℹ️ Información")

st.sidebar.info(f"""
**Registros totales:** {len(df_ventas):,}  
**Registros filtrados:** {len(df_filtered):,}  
**Periodo:** {df_ventas['FechaFactura'].min().strftime('%Y-%m-%d')} a {df_ventas['FechaFactura'].max().strftime('%Y-%m-%d')}

**Nota:** Excluye devoluciones (Cantidad > 0)
""")

# Validación de valores por año
st.sidebar.markdown("---")
st.sidebar.markdown("### ✅ Validación Ingreso/Año")

for ano in sorted(df_ventas["Año"].unique()):
    df_ano = df_ventas[df_ventas["Año"] == ano]
    ingreso = df_ano["Ingreso"].sum()
    facturas = df_ano["Factura"].nunique()
    st.sidebar.success(f"**{ano}**: ${ingreso:,.2f}\n({facturas:,} facturas)")

st.sidebar.markdown("---")
st.sidebar.caption("💡 **Filtro aplicado:** Cantidad > 0 (sin devoluciones)")
st.sidebar.caption("Desarrollado por: Edwin Bernardo Villa Sánchez")
st.sidebar.caption(f"Última actualización: {datetime.now().strftime('%d/%m/%Y')}")

# =========================================================
# 1. OVERVIEW GENERAL
# =========================================================
if section == "🏠 Overview General":
    
    st.markdown('<p class="main-header">📊 Dashboard Analítico de Ventas</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Análisis Integral de Datos Transaccionales</p>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_ingresos = df_filtered["Ingreso"].sum()
    total_facturas = df_filtered["Factura"].nunique()
    total_clientes = df_filtered["IDCliente"].nunique()
    total_productos = df_filtered["CodigoStock"].nunique()
    
    with col1:
        st.metric(
            label="💰 Ingreso Total",
            value=f"${total_ingresos:,.2f}",
            delta=f"{(total_ingresos / df_ventas['Ingreso'].sum() * 100):.1f}% del total"
        )
    
    with col2:
        st.metric("🧾 Facturas", f"{total_facturas:,}")
    
    with col3:
        st.metric("👥 Clientes", f"{total_clientes:,}")
    
    with col4:
        st.metric("📦 Productos", f"{total_productos:,}")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Ingreso y Facturas por Año (Pregunta 1)")
        
        df_anual = df_filtered.groupby("Año", as_index=False).agg({
            "Ingreso": "sum",
            "Factura": "nunique"
        }).rename(columns={"Factura": "NumeroFacturas"})
        
        fig = px.bar(
            df_anual,
            x="Año",
            y="Ingreso",
            text="Ingreso",
            color="Ingreso",
            color_continuous_scale="Blues"
        )
        fig.update_traces(texttemplate='$%{text:,.2f}', textposition='outside')
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(
            df_anual.style.format({
                "Ingreso": "${:,.2f}",
                "NumeroFacturas": "{:,}"
            }),
            use_container_width=True
        )
    
    with col2:
        st.subheader("🌍 Top 10 Países")
        df_paises = df_filtered.groupby("Pais", as_index=False)["Ingreso"].sum().sort_values("Ingreso", ascending=False).head(10)
        fig = px.pie(df_paises, names="Pais", values="Ingreso", hole=0.4)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    <div class="insight-box">
        <strong>💡 Insight Clave:</strong><br>
        Dataset con <strong>{len(df_ventas):,} transacciones positivas</strong> (excluyendo {len(df_devoluciones):,} devoluciones) 
        de <strong>{df_ventas['IDCliente'].nunique():,} clientes</strong> 
        en <strong>{df_ventas['Pais'].nunique()} países</strong>.
        Ingreso total: <strong>${df_ventas['Ingreso'].sum():,.2f}</strong>
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# 2. ANÁLISIS TEMPORAL
# =========================================================
elif section == "📈 Análisis Temporal":
    
    st.markdown('<p class="main-header">📈 Análisis Temporal</p>', unsafe_allow_html=True)
    st.subheader("📅 Evolución Mensual (Pregunta 3)")
    
    df_mensual = df_filtered.groupby("AñoMes", as_index=False).agg({
        "Ingreso": "sum",
        "Factura": "nunique"
    }).rename(columns={"Factura": "NumeroFacturas"})
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_mensual["AñoMes"],
        y=df_mensual["Ingreso"],
        mode='lines+markers',
        line=dict(color='#1976D2', width=3),
        marker=dict(size=8),
        hovertemplate='<b>%{x}</b><br>$%{y:,.2f}<extra></extra>'
    ))
    
    fig.update_layout(
        title="Evolución Mensual del Ingreso",
        xaxis_title="Periodo",
        yaxis_title="Ingreso ($)",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Promedio Mensual", f"${df_mensual['Ingreso'].mean():,.2f}")
    col2.metric("📈 Máximo", df_mensual.loc[df_mensual["Ingreso"].idxmax(), "AñoMes"])
    col3.metric("📉 Mínimo", df_mensual.loc[df_mensual["Ingreso"].idxmin(), "AñoMes"])
    
    st.dataframe(
        df_mensual.style.format({
            "Ingreso": "${:,.2f}",
            "NumeroFacturas": "{:,}"
        }),
        use_container_width=True
    )

# =========================================================
# 3. ANÁLISIS GEOGRÁFICO
# =========================================================
elif section == "🌍 Análisis Geográfico":
    
    st.markdown('<p class="main-header">🌍 Análisis Geográfico</p>', unsafe_allow_html=True)
    st.subheader("🏆 Ranking de Países")
    
    df_paises = df_filtered.groupby("Pais", as_index=False).agg({
        "Ingreso": "sum",
        "Factura": "nunique",
        "IDCliente": "nunique"
    }).rename(columns={"Factura": "NumeroFacturas", "IDCliente": "ClientesUnicos"})
    df_paises = df_paises.sort_values("Ingreso", ascending=False)
    df_paises["TicketPromedio"] = df_paises["Ingreso"] / df_paises["NumeroFacturas"]
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = px.bar(
            df_paises.head(15),
            x="Pais",
            y="Ingreso",
            text="Ingreso",
            color="Ingreso",
            color_continuous_scale="Viridis"
        )
        fig.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        fig.update_layout(title="Top 15 Países", height=500, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.dataframe(
            df_paises.head(10).style.format({
                "Ingreso": "${:,.2f}",
                "NumeroFacturas": "{:,}",
                "ClientesUnicos": "{:,}",
                "TicketPromedio": "${:,.2f}"
            }),
            use_container_width=True,
            height=500
        )
    
    # Crecimiento interanual
    if len(año_seleccionado) > 1:
        st.markdown("---")
        st.subheader("📊 Crecimiento Interanual (Pregunta 6)")
        
        df_crecimiento = df_filtered.groupby(["Pais", "Año"], as_index=False)["Ingreso"].sum()
        df_pivot = df_crecimiento.pivot(index="Pais", columns="Año", values="Ingreso").fillna(0)
        
        años_ordenados = sorted(df_pivot.columns)
        if len(años_ordenados) >= 2:
            df_pivot["Crecimiento"] = ((df_pivot[años_ordenados[-1]] - df_pivot[años_ordenados[-2]]) / 
                                        df_pivot[años_ordenados[-2]].replace(0, np.nan) * 100)
            df_pivot = df_pivot.sort_values("Crecimiento", ascending=False).head(10)
            
            fig = px.bar(
                df_pivot.reset_index(),
                x="Pais",
                y="Crecimiento",
                text="Crecimiento",
                color="Crecimiento",
                color_continuous_scale="RdYlGn"
            )
            fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
            fig.update_layout(title=f"Top 10 Países por Crecimiento ({años_ordenados[-2]} → {años_ordenados[-1]})", height=400)
            st.plotly_chart(fig, use_container_width=True)

# =========================================================
# 4. ANÁLISIS DE CLIENTES
# =========================================================
elif section == "👥 Análisis de Clientes":
    
    st.markdown('<p class="main-header">👥 Análisis de Clientes</p>', unsafe_allow_html=True)
    st.subheader("🏆 Top 20 Clientes (Pregunta 5)")
    
    df_clientes = df_filtered.groupby(["IDCliente", "Pais"], as_index=False).agg({
        "Ingreso": "sum",
        "Factura": "nunique"
    }).rename(columns={"Factura": "NumeroFacturas", "Ingreso": "IngresoTotal"})
    
    df_clientes["ValorPromedio"] = df_clientes["IngresoTotal"] / df_clientes["NumeroFacturas"]
    df_clientes = df_clientes.sort_values("IngresoTotal", ascending=False).head(20)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = px.bar(
            df_clientes,
            x="IDCliente",
            y="IngresoTotal",
            color="Pais",
            title="Top 20 Clientes"
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.dataframe(
            df_clientes.style.format({
                "IngresoTotal": "${:,.2f}",
                "NumeroFacturas": "{:,}",
                "ValorPromedio": "${:,.2f}"
            }),
            use_container_width=True,
            height=500
        )
    
    top_cliente = df_clientes.iloc[0]
    st.markdown(f"""
    <div class="insight-box">
        <strong>💡 Cliente Top:</strong><br>
        Cliente <strong>{top_cliente['IDCliente']}</strong> de <strong>{top_cliente['Pais']}</strong> 
        generó <strong>${top_cliente['IngresoTotal']:,.2f}</strong> en <strong>{top_cliente['NumeroFacturas']}</strong> transacciones.
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# 5. ANÁLISIS DE PRODUCTOS
# =========================================================
elif section == "📦 Análisis de Productos":
    
    st.markdown('<p class="main-header">📦 Análisis de Productos</p>', unsafe_allow_html=True)
    st.subheader("🏆 Top 10 Productos (Pregunta 2)")
    
    df_productos = df_filtered.groupby(["CodigoStock", "Descripcion"], as_index=False).agg({
        "Ingreso": "sum",
        "Cantidad": "sum"
    }).rename(columns={"Ingreso": "IngresoTotal", "Cantidad": "UnidadesVendidas"})
    df_productos = df_productos.sort_values("IngresoTotal", ascending=False).head(10)
    
    fig = px.bar(
        df_productos,
        x="IngresoTotal",
        y="Descripcion",
        orientation='h',
        text="IngresoTotal",
        color="IngresoTotal",
        color_continuous_scale="Teal"
    )
    fig.update_traces(texttemplate='$%{text:,.2f}', textposition='outside')
    fig.update_layout(title="Top 10 Productos", height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    st.dataframe(
        df_productos.style.format({
            "IngresoTotal": "${:,.2f}",
            "UnidadesVendidas": "{:,.0f}"
        }),
        use_container_width=True
    )
    
    if df_productos_estacionales is not None:
        st.markdown("---")
        st.subheader("📅 Productos Estacionales (Pregunta 17)")
        st.dataframe(df_productos_estacionales.head(20), use_container_width=True)

# =========================================================
# 6. DEVOLUCIONES
# =========================================================
elif section == "🔄 Devoluciones":
    
    st.markdown('<p class="main-header">🔄 Devoluciones</p>', unsafe_allow_html=True)
    st.subheader("⚠️ Análisis de Devoluciones (Pregunta 7)")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("📦 Líneas Devolución", f"{len(df_devoluciones):,}")
    col2.metric("💸 Impacto", f"${abs(df_devoluciones['Ingreso'].sum()):,.2f}")
    
    if not df_devoluciones.empty:
        # Análisis por país
        df_dev_pais = df_devoluciones.groupby("Pais", as_index=False)["Ingreso"].sum()
        df_dev_pais["ImpactoAbsoluto"] = abs(df_dev_pais["Ingreso"])
        df_dev_pais = df_dev_pais.sort_values("ImpactoAbsoluto", ascending=False).head(15)
        
        fig = px.bar(
            df_dev_pais,
            x="Pais",
            y="ImpactoAbsoluto",
            text="ImpactoAbsoluto",
            color="ImpactoAbsoluto",
            color_continuous_scale="Reds"
        )
        fig.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        fig.update_layout(title="Top 15 Países por Impacto de Devoluciones", height=500, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    <div class="warning-box">
        <strong>⚠️ Alerta:</strong> {len(df_devoluciones):,} líneas con devoluciones, 
        impacto: ${abs(df_devoluciones['Ingreso'].sum()):,.2f}
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# 7. SEGMENTACIÓN RFM
# =========================================================
elif section == "🎯 Segmentación RFM":
    
    st.markdown('<p class="main-header">🎯 Segmentación RFM</p>', unsafe_allow_html=True)
    
    if df_rfm is not None:
        st.subheader("📊 Distribución por Segmento (Pregunta 12)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(df_rfm, names="Segmento", values="NumeroClientes", 
                        title="Clientes por Segmento", hole=0.4)
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.pie(df_rfm, names="Segmento", values="IngresoTotal",
                        title="Ingresos por Segmento", hole=0.4)
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(df_rfm, use_container_width=True)
    else:
        st.warning("⚠️ Archivo RFM no encontrado")
        st.info("Ejecuta el script de análisis RFM para generar este dataset.")

# =========================================================
# FOOTER
# =========================================================
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; color: #888;">
    <p><strong>Dashboard Analítico - Prueba Técnica</strong></p>
    <p><strong>Edwin Bernardo Villa Sánchez</strong> | Enero 2026</p>
    <p>Fuente: {DB_PATH.name} | Periodo: 2009-2011</p>
    <p><em>Nota: Ingresos calculados con Cantidad > 0 (excluye devoluciones)</em></p>
</div>
""", unsafe_allow_html=True)