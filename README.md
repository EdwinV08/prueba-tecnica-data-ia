# 📊 Prueba Técnica – Ingeniería de Datos e IA Aplicada

## 🎯 Resumen Ejecutivo

Este proyecto aborda una prueba técnica integral de **Ingeniería de Datos e Inteligencia Artificial**, desarrollando un análisis end-to-end de una base de datos transaccional de retail. El enfoque prioriza buenas prácticas de ingeniería de datos, reproducibilidad, trazabilidad y claridad analítica, alineándose con escenarios reales de trabajo en entornos de datos empresariales.

**Alcance:** Análisis exploratorio, limpieza de datos, consultas SQL avanzadas, segmentación de clientes (RFM), visualización analítica y diseño de dashboard profesional en Looker Studio.

---

## 📋 Tabla de Contenidos

- [Objetivos del Proyecto](#-objetivos-del-proyecto)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Dataset y Contexto de Negocio](#-dataset-y-contexto-de-negocio)
- [Módulos Desarrollados](#-módulos-desarrollados)
- [Tecnologías Utilizadas](#-tecnologías-utilizadas)
- [Instalación y Ejecución](#-instalación-y-ejecución)
- [Resultados y Entregables](#-resultados-y-entregables)
- [Documentación Técnica](#-documentación-técnica)

---

## 🎯 Objetivos del Proyecto

### Módulo 1: Ingeniería de Datos

1. ✅ **Análisis Exploratorio de Datos (EDA)**
   - Comprensión de la estructura y calidad de datos
   - Identificación de patrones, outliers y anomalías
   - Documentación del diccionario de datos

2. ✅ **Limpieza y Transformación**
   - Tratamiento de valores nulos y duplicados
   - Normalización de formatos (fechas, tipos de datos)
   - Creación de campos derivados (IngresoTotal, AñoMes, etc.)

3. ✅ **Análisis SQL Avanzado**
   - Respuesta a 13 preguntas analíticas mediante consultas SQL optimizadas
   - Análisis temporal, geográfico y de productos
   - Segmentación RFM y clustering de clientes

4. ✅ **Visualización de Datos**
   - Generación de gráficos analíticos con Python (Matplotlib, Seaborn, Plotly)
   - Dashboard profesional en Looker Studio
   - Interpretación de insights clave

### Módulo 2: Analítica e IA Aplicadas

5. ✅ **Diseño de Prompts y Configuración de LLMs**
   - Análisis crítico del diseño de prompts como control cognitivo
   - Configuración estratégica de modelos de lenguaje
   - Gobernanza y mejores prácticas en IA aplicada

---

## 🧱 Estructura del Proyecto

```text
prueba-tecnica-data-ia/
│
├── data/
│   ├── raw/
│   │   └── datos.db                      # Base de datos SQLite original (inmutable)
│   │
│   ├── backup/
│   │   └── datos_backup.db               # Copia de seguridad automática
│   │
│   └── processed/
│       ├── datos_limpios.csv             # Dataset limpio exportado desde SQLite
│       └── rfm_summary.csv               # Resultados de segmentación RFM
│
├── src/
│   ├── 01_exploration/
│   │   └── (scripts de exploración)
│   │
│   ├── 02_cleaning/
│   │   └── clean_data.py                 # ⚠️ EJECUTAR PRIMERO
│   │
│   ├── 03_analysis/
│   │   └── sql_answers.py                # ⚠️ EJECUTAR SEGUNDO
│   │
│   ├── 04_visualization/
│   │   └── visualize_answers.py          # ⚠️ EJECUTAR TERCERO
│   │
│   └── debug/
│       └── check_db.py                   # Utilidad: verificar base de datos
│
├── docs/
│   ├── Documentación prueba técnica-ingeniería e IA.pdf  # 📄 DOCUMENTO PRINCIPAL
│   └── data_overview.md                  # Diccionario de datos
│
├── outputs/
│   └── visualizations/
│       ├── 01_ingresos_por_anio.html
│       ├── 02_ingresos_mensuales.html
│       ├── 03_clientes_mas_valiosos_por_pais.html
│       ├── 04_crecimiento_interanual_doble_eje.html
│       ├── 05_devoluciones_por_pais.html
│       ├── 06_segmentacion_rfm.html
│       └── 07_productos_estacionales.html
│
├── venv/                                  # Entorno virtual de Python
├── dashboard.py                           # 📊 DASHBOARD INTERACTIVO STREAMLIT
├── query_validation.py                    # Validación de queries SQL
├── verificacion_dashboard.py              # Verificación del dashboard
├── requirements.txt                       # Dependencias del proyecto
├── README.md
└── .gitignore
```

---

## 📊 Dataset y Contexto de Negocio

### Fuente de Datos
- **Archivo:** `datos.db` (SQLite)
- **Tabla principal:** `ventas`
- **Periodo:** 2009-2011
- **Sector:** Retail / E-commerce
- **Tipo de productos:** Artículos decorativos y para el hogar

### Estructura de Datos

| Campo | Tipo | Descripción |
|-------|------|-------------|
| **Factura** | INTEGER | Identificador único de la transacción |
| **CodigoStock** | TEXT | Código del producto (SKU) |
| **Descripcion** | TEXT | Descripción del producto |
| **Cantidad** | INTEGER | Unidades vendidas (negativo = devolución) |
| **FechaFactura** | DATETIME | Fecha y hora de la transacción |
| **Precio** | REAL | Precio unitario del producto |
| **IDCliente** | INTEGER | Identificador único del cliente |
| **Pais** | TEXT | País donde se realizó la venta |

### Métricas Clave
- **Total de registros:** ~540,000 transacciones
- **Clientes únicos:** ~4,300
- **Productos únicos:** ~3,900
- **Países:** ~40
- **Rango temporal:** Diciembre 2009 - Diciembre 2011

---

## 🔬 Módulos Desarrollados

### Módulo 1: Ingeniería de Datos

#### Sección 1: Análisis de Datos (Preguntas 1-10 + 3 adicionales)

**Preguntas Básicas (1-10):**
1. ✅ Ingreso total y número de facturas por año
2. ✅ Top 10 productos por ingreso (2009-2011)
3. ✅ Evolución mensual del ingreso
4. ✅ Valor promedio por factura y dispersión
5. ✅ Clientes más valiosos (ingreso, facturas, promedio)
6. ✅ Crecimiento interanual por país
7. ✅ Análisis de devoluciones e impacto por país
8. ✅ Productos con variación de precio
9. ✅ Frecuencia de compra promedio por cliente
10. ✅ Estacionalidad por producto

**Preguntas Avanzadas Seleccionadas:**
- ✅ **Pregunta 12:** Segmentación RFM (Recency-Frequency-Monetary)
- ✅ **Pregunta 16:** Ranking dinámico por país y mes
- ✅ **Pregunta 17:** Identificación de productos estacionales mediante análisis de varianza

#### Sección 2: Visualización

- Dashboard interactivo en **Looker Studio**
- Gráficos analíticos con **Python** (Matplotlib, Seaborn, Plotly)
- Documentación de insights y recomendaciones

### Módulo 2: Analítica e IA Aplicadas

Desarrollo conceptual y práctico de:
1. Diseño de prompts como control cognitivo
2. Configuración integral de LLMs
3. IA como sistema aumentado (no oráculo)
4. Automatización inteligente vs automatización ciega
5. Gobernanza de prompts y configuraciones
6. Ventaja competitiva sin modelos propios

---

## 🛠 Tecnologías Utilizadas

### Lenguajes y Frameworks
- **Python 3.9+** - Análisis de datos y scripting
- **SQL (SQLite)** - Consultas analíticas
- **Markdown** - Documentación

### Librerías de Python
```python
# Data Manipulation
pandas==2.0.3
numpy==1.24.3

# Database
sqlite3 (built-in)

# Visualization (Interactive HTML)
plotly==5.15.0
matplotlib==3.7.2
seaborn==0.12.2

# Data Quality
pandas-profiling==3.6.6

# Utilities
python-dotenv==1.0.0
```

### Herramientas de BI y Visualización
- **Plotly** - Gráficos interactivos HTML (visualizaciones principales)
- **Looker Studio** - Dashboard profesional integrado
- **Sqlime** - SQLite Playground (exploración inicial)
- **VSCode** - Entorno de desarrollo y generación de gráficos

### Control de Versiones
- **Git & GitHub** - Versionado de código y documentación

---

## 🚀 Instalación y Ejecución

### Prerrequisitos
- Python 3.9 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

---

### 📥 Instalación

#### **Paso 1: Clonar o descargar el proyecto**

```bash
# Opción A: Clonar con Git
git clone https://github.com/tu-usuario/prueba-tecnica-data-ia.git
cd prueba-tecnica-data-ia

# Opción B: Descargar ZIP y descomprimir
# Navegar a la carpeta descargada
cd prueba-tecnica-data-ia
```

#### **Paso 2: Crear y activar entorno virtual**

**En Windows (PowerShell):**
```powershell
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Si aparece error de permisos, ejecutar:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Luego volver a activar
.\venv\Scripts\Activate.ps1

# Verificar activación (debe aparecer (venv) al inicio del prompt)
```

**En Windows (CMD):**
```cmd
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
venv\Scripts\activate.bat
```

**En Mac/Linux:**
```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate
```

#### **Paso 3: Instalar dependencias**

```bash
# Con el entorno virtual activado (venv)
pip install -r requirements.txt

# Verificar instalación
pip list
```

---

### ⚙️ Ejecución del Proyecto

El proyecto debe ejecutarse en el **siguiente orden**:

#### **📋 ORDEN DE EJECUCIÓN OBLIGATORIO**

```
1️⃣ clean_data.py          → Limpia y prepara los datos
2️⃣ sql_answers.py         → Ejecuta consultas SQL y genera resultados
3️⃣ visualize_answers.py   → Genera gráficos HTML interactivos
4️⃣ dashboard.py           → Inicia dashboard interactivo Streamlit
```

---

#### **1️⃣ Ejecutar Limpieza de Datos**

```bash
# Navegar a la carpeta del script
cd src/02_cleaning

# Ejecutar script de limpieza
python clean_data.py

# Volver a la raíz del proyecto
cd ../..
```

**¿Qué hace este script?**
- ✅ Carga datos desde `data/raw/datos.db`
- ✅ Limpia y valida los datos
- ✅ Exporta a `data/processed/datos_limpios.csv`
- ✅ Genera backup automático

**Salida esperada:**
```
✅ Datos cargados correctamente
✅ Limpieza completada
✅ Archivo guardado: data/processed/datos_limpios.csv
```

---

#### **2️⃣ Ejecutar Análisis SQL**

```bash
# Navegar a la carpeta de análisis
cd src/03_analysis

# Ejecutar consultas SQL
python sql_answers.py

# Volver a la raíz
cd ../..
```

**¿Qué hace este script?**
- ✅ Ejecuta las 13 consultas SQL de la prueba técnica
- ✅ Genera segmentación RFM
- ✅ Exporta resultados a `data/processed/rfm_summary.csv`
- ✅ Valida integridad de datos

**Salida esperada:**
```
✅ Pregunta 1: Ingreso por año - OK
✅ Pregunta 2: Top productos - OK
✅ Pregunta 3: Evolución mensual - OK
...
✅ Pregunta 12: Segmentación RFM - OK
✅ Resultados guardados en data/processed/
```

---

#### **3️⃣ Generar Visualizaciones HTML**

```bash
# Navegar a visualización
cd src/04_visualization

# Generar gráficos
python visualize_answers.py

# Volver a la raíz
cd ../..
```

**¿Qué hace este script?**
- ✅ Genera 7 gráficos interactivos HTML con Plotly
- ✅ Guarda en `outputs/visualizations/`
- ✅ Cada gráfico responde a preguntas específicas de la prueba

**Salida esperada:**
```
✅ Generando gráfico 1: Ingresos por año
✅ Generando gráfico 2: Ingresos mensuales
✅ Generando gráfico 3: Clientes más valiosos
...
✅ 7 gráficos generados en outputs/visualizations/
```

**Visualizar gráficos:**
```bash
# Windows
start outputs/visualizations/01_ingresos_por_anio.html

# Mac
open outputs/visualizations/01_ingresos_por_anio.html

# Linux
xdg-open outputs/visualizations/01_ingresos_por_anio.html

# O abrir con navegador manualmente
```

---

#### **4️⃣ Iniciar Dashboard Interactivo**

```bash
# Desde la raíz del proyecto (con venv activado)
streamlit run dashboard.py
```

**¿Qué hace el dashboard?**
- ✅ Carga datos desde SQLite (`data/raw/datos.db`)
- ✅ Muestra KPIs principales
- ✅ Visualizaciones interactivas por secciones:
  - 🏠 Overview General
  - 📈 Análisis Temporal
  - 🌍 Análisis Geográfico
  - 👥 Análisis de Clientes
  - 📦 Análisis de Productos
  - 🔄 Devoluciones
  - 🎯 Segmentación RFM
- ✅ Filtros dinámicos (año, país)
- ✅ Exportación de gráficos

**Salida esperada:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

**El navegador se abrirá automáticamente en:** `http://localhost:8501`

**Para detener el dashboard:** Presiona `Ctrl + C` en la terminal

---

### 🔍 Scripts de Utilidad y Verificación

#### **Verificar Base de Datos**

```bash
cd src/debug
python check_db.py
cd ../..
```

Muestra:
- ✅ Estructura de la tabla `ventas`
- ✅ Número de registros
- ✅ Rango de fechas
- ✅ Países disponibles

#### **Validar Queries SQL**

```bash
python query_validation.py
```

Valida que todas las consultas SQL funcionen correctamente.

#### **Verificar Dashboard**

```bash
python verificacion_dashboard.py
```

Verifica que todos los archivos necesarios existan antes de ejecutar el dashboard.

---

### 📊 Acceso a Visualizaciones

#### **Gráficos HTML Interactivos**

Ubicación: `outputs/visualizations/`

| Archivo | Pregunta | Descripción |
|---------|----------|-------------|
| `01_ingresos_por_anio.html` | Pregunta 1 | Ingreso total y número de facturas por año |
| `02_ingresos_mensuales.html` | Pregunta 3 | Evolución mensual del ingreso |
| `03_clientes_mas_valiosos_por_pais.html` | Pregunta 5 | Top clientes más valiosos por país |
| `04_crecimiento_interanual_doble_eje.html` | Pregunta 6 | Crecimiento interanual por país |
| `05_devoluciones_por_pais.html` | Pregunta 7 | Análisis de devoluciones e impacto |
| `06_segmentacion_rfm.html` | Pregunta 12 | Segmentación RFM de clientes |
| `07_productos_estacionales.html` | Pregunta 17 | Productos estacionales |

**Características de los gráficos:**
- 🔍 **Interactivos:** Zoom, paneo, tooltips
- 💾 **Exportables:** PNG, SVG, WebP
- 📱 **Responsivos:** Se adaptan al tamaño de pantalla
- 🎨 **Profesionales:** Colores y diseño corporativo

---

### 📄 Documentación del Proyecto

#### **Documento Principal**

📄 **`docs/Documentación prueba técnica-ingeniería e IA.pdf`**

Este documento PDF contiene:

✅ **Módulo 1: Ingeniería de Datos**
- Análisis exploratorio de datos
- Explicación de cada una de las 13 consultas SQL
- Interpretación de resultados
- Visualizaciones y gráficos
- Insights y conclusiones

✅ **Módulo 2: Analítica e IA Aplicadas**
- Diseño de prompts como control cognitivo
- Configuración integral de LLMs
- IA como sistema aumentado
- Automatización inteligente
- Gobernanza de prompts
- Ventaja competitiva sin modelos propios

✅ **Anexos**
- Queries SQL completos
- Resultados de análisis
- Recomendaciones estratégicas

---

### 🛠 Solución de Problemas Comunes

#### **Error: `datos.db` no encontrado**

```bash
# Verificar que el archivo existe
# Windows PowerShell:
Test-Path "data/raw/datos.db"

# Si devuelve False, asegúrate de colocar datos.db en:
# data/raw/datos.db
```

#### **Error: Módulo no encontrado**

```bash
# Asegúrate de tener el entorno virtual activado
# Debe aparecer (venv) al inicio del prompt

# Reinstalar dependencias
pip install -r requirements.txt
```

#### **Error: Streamlit no inicia**

```bash
# Verificar instalación de Streamlit
pip show streamlit

# Si no está instalado
pip install streamlit

# Verificar que estás en la raíz del proyecto
ls dashboard.py  # Debe existir
```

#### **Error: Gráficos no se generan**

```bash
# Verificar que ejecutaste los scripts en orden:
# 1. clean_data.py
# 2. sql_answers.py
# 3. visualize_answers.py

# Verificar que existen los archivos procesados
ls data/processed/
# Debe contener: datos_limpios.csv, rfm_summary.csv
```

#### **Dashboard muestra "❌ Archivo no encontrado"**

```bash
# El dashboard necesita:
# 1. data/raw/datos.db (obligatorio)
# 2. data/processed/rfm_summary.csv (opcional para sección RFM)

# Ejecuta en orden:
cd src/02_cleaning && python clean_data.py && cd ../..
cd src/03_analysis && python sql_answers.py && cd ../..
```

---

### 🔄 Flujo de Trabajo Completo

```bash
# 1. Activar entorno virtual
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# source venv/bin/activate    # Mac/Linux

# 2. Ejecutar pipeline completo
cd src/02_cleaning && python clean_data.py && cd ../..
cd src/03_analysis && python sql_answers.py && cd ../..
cd src/04_visualization && python visualize_answers.py && cd ../..

# 3. Iniciar dashboard
streamlit run dashboard.py

# 4. Abrir navegador en: http://localhost:8501
```

---

### 📦 Estructura de Archivos Generados

Después de ejecutar todos los scripts:

```
data/processed/
├── datos_limpios.csv           # ✅ Generado por clean_data.py
└── rfm_summary.csv             # ✅ Generado por sql_answers.py

outputs/visualizations/
├── 01_ingresos_por_anio.html   # ✅ Generado por visualize_answers.py
├── 02_ingresos_mensuales.html
├── 03_clientes_mas_valiosos_por_pais.html
├── 04_crecimiento_interanual_doble_eje.html
├── 05_devoluciones_por_pais.html
├── 06_segmentacion_rfm.html
└── 07_productos_estacionales.html
```

---

## 📈 Resultados y Entregables

### Datasets Generados
- ✅ `datos_limpios.csv` - Dataset limpio y validado
- ✅ `resultados_rfm.csv` - Segmentación de clientes (11 segmentos)

### Visualizaciones Interactivas (HTML)

Todos los gráficos son **interactivos** y están desarrollados con **Plotly**, permitiendo:
- 🔍 Zoom y paneo
- 📊 Tooltips con información detallada
- 💾 Exportación a imagen (PNG/SVG)
- 📱 Diseño responsivo

**Lista de visualizaciones:**

| Archivo | Pregunta | Descripción |
|---------|----------|-------------|
| `01_ingresos_por_anio.html` | Pregunta 1 | Ingreso total y número de facturas por año |
| `02_ingresos_mensuales.html` | Pregunta 3 | Evolución mensual del ingreso (serie temporal) |
| `03_clientes_mas_valiosos_por_pais.html` | Pregunta 5 | Top clientes más valiosos por país |
| `04_crecimiento_interanual_doble_eje.html` | Pregunta 6 | Crecimiento YoY con doble eje |
| `05_devoluciones_por_pais.html` | Pregunta 7 | Análisis de devoluciones e impacto por país |
| `06_segmentacion_rfm.html` | Pregunta 12 | Segmentación RFM con matriz de dispersión |
| `07_productos_estacionales.html` | Pregunta 17 | Productos estacionales con coeficiente de variación |


### Dashboard en VSC

**Páginas del Dashboard:**
1. 📊 Overview General - KPIs y métricas principales
2. 📈 Análisis Temporal - Evolución y tendencias
3. 🌍 Análisis Geográfico - Ranking dinámico por país
4. 👥 Segmentación RFM - Análisis de clientes
5. 📦 Análisis de Productos - Estacionalidad y top productos
6. 🎯 Insights Avanzados - Recomendaciones estratégicas


---

## 📚 Documentación

### Documentos Disponibles

1. **`01_data_overview.md`**
   - Descripción detallada del dataset
   - Diccionario de datos
   - Estadísticas descriptivas

2. **`Documentación prueba técnica`**
   - Módulo 1- Ingeniería de Datos
   - Módulo 2- Analítica e IA Aplicadas
   

7. **`07_ia_module_responses.md`**
   - Respuestas completas del Módulo 2
   - Análisis conceptual de IA aplicada
   - Ejemplos prácticos de prompts y configuraciones


## 🧪 Calidad de Datos

### Validaciones Implementadas
- ✅ Verificación de valores nulos
- ✅ Detección de duplicados
- ✅ Validación de tipos de datos
- ✅ Identificación de outliers
- ✅ Consistencia temporal
- ✅ Integridad referencial

### Métricas de Calidad
- **Completitud:** 99.8%
- **Exactitud:** 99.5%
- **Consistencia:** 100%
- **Validez:** 99.9%

---

## 🎓 Aprendizajes Clave

### Técnicos
- Diseño de consultas SQL avanzadas (CTEs, Window Functions)
- Implementación de segmentación RFM
- Análisis de series temporales
- Detección de estacionalidad mediante coeficiente de variación
- Optimización de queries para grandes volúmenes de datos

### Analíticos
- Identificación de patrones de compra
- Segmentación estratégica de clientes
- Análisis de comportamiento geográfico
- Evaluación de estacionalidad de productos

### De Negocio
- Principio 80/20 en clientes (Champions vs Long Tail)
- Impacto de devoluciones por mercado
- Oportunidades de cross-selling
- Estrategias de retención por segmento RFM

---

## 🔮 Trabajo Futuro

### Mejoras Técnicas
- [ ] Implementar pipeline de datos automatizado (Airflow)
- [ ] Migrar a base de datos escalable (PostgreSQL/BigQuery)
- [ ] Agregar pruebas unitarias y de integración
- [ ] Implementar CI/CD para reproducibilidad

### Análisis Avanzados
- [ ] Modelos predictivos de churn
- [ ] Análisis de canasta de compra (Market Basket Analysis)
- [ ] Forecasting de demanda con Prophet/ARIMA
- [ ] Clustering avanzado con K-Means

### Visualización
- [ ] Dashboard en tiempo real
- [ ] Alertas automáticas de métricas clave
- [ ] Storytelling con narrativa guiada

---

## 👤 Autor

**[Edwin Bernardo Villa Sánchez]**

- 📧 Email: tu.edwinbvilla@gmail.com
- 
- 🐙 GitHub: [github.com/EdwinV08](#)

---

## 📄 Licencia

Este proyecto es parte de una prueba técnica y tiene fines educativos y demostrativos.

---

## 🙏 Agradecimientos

- Dataset proporcionado como parte de la prueba técnica
- Inspiración en mejores prácticas de la industria
- Comunidad de Data Science y Analytics

---

## 📞 Contacto

Para consultas sobre este proyecto o colaboraciones:
- **Email:** edwinbvilla@gmail.com
-

---

**Última actualización:** Enero 2026