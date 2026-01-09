"""
Script de Diagnóstico Completo para el Dashboard
Ejecuta este script PRIMERO para identificar problemas
"""

import sys
from pathlib import Path

def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def check_status(condition, success_msg, fail_msg):
    if condition:
        print(f"   ✅ {success_msg}")
        return True
    else:
        print(f"   ❌ {fail_msg}")
        return False

print_section("DIAGNÓSTICO DEL DASHBOARD - INICIO")

# 1. Verificar ubicación
print("\n📂 UBICACIÓN DEL PROYECTO")
current_dir = Path.cwd()
print(f"   Directorio actual: {current_dir}")

# 2. Verificar estructura de archivos
print("\n📁 ESTRUCTURA DE ARCHIVOS")

# Verificar base de datos
db_path = Path("data/raw/datos.db")
db_exists = check_status(
    db_path.exists(),
    f"Base de datos encontrada: {db_path}",
    f"Base de datos NO encontrada: {db_path.absolute()}"
)

if db_exists:
    size_kb = db_path.stat().st_size / 1024
    print(f"      Tamaño: {size_kb:.2f} KB")

# Verificar carpeta processed
processed_path = Path("data/processed")
processed_exists = check_status(
    processed_path.exists(),
    f"Carpeta processed encontrada",
    f"Carpeta processed NO encontrada (se creará automáticamente)"
)

# Verificar archivos opcionales
rfm_path = Path("data/processed/rfm_summary.csv")
rfm_exists = rfm_path.exists()
print(f"   {'✅' if rfm_exists else '⚠️ '} RFM Summary: {'Encontrado' if rfm_exists else 'No encontrado (opcional)'}")

# 3. Verificar librerías
print("\n📦 LIBRERÍAS REQUERIDAS")

required_packages = {
    'streamlit': 'streamlit',
    'pandas': 'pandas',
    'plotly': 'plotly',
    'numpy': 'numpy'
}

missing_packages = []
for import_name, package_name in required_packages.items():
    try:
        __import__(import_name)
        print(f"   ✅ {package_name}")
    except ImportError:
        print(f"   ❌ {package_name} - NO INSTALADO")
        missing_packages.append(package_name)

# 4. Verificar contenido de la base de datos (si existe)
if db_exists:
    print("\n🗄️  CONTENIDO DE LA BASE DE DATOS")
    try:
        import sqlite3
        import pandas as pd
        
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        
        # Listar tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        print(f"   Tablas encontradas: {tables}")
        
        # Verificar tabla ventas
        if 'ventas' in tables:
            # Contar registros
            df_count = pd.read_sql_query("SELECT COUNT(*) as total FROM ventas", conn)
            total = df_count['total'].iloc[0]
            print(f"   ✅ Tabla 'ventas': {total:,} registros")
            
            # Mostrar columnas
            df_sample = pd.read_sql_query("SELECT * FROM ventas LIMIT 1", conn)
            cols = list(df_sample.columns)
            print(f"   Columnas disponibles ({len(cols)}): {', '.join(cols[:5])}...")
            
            # Verificar columnas requeridas
            required_cols = ['Factura', 'CodigoStock', 'Descripcion', 'Cantidad', 
                            'FechaFactura', 'Precio', 'IDCliente', 'Pais']
            missing_cols = [col for col in required_cols if col not in cols]
            
            if missing_cols:
                print(f"   ⚠️  Columnas faltantes: {missing_cols}")
            else:
                print(f"   ✅ Todas las columnas requeridas presentes")
                
        else:
            print(f"   ❌ Tabla 'ventas' NO encontrada")
            print(f"      Las tablas disponibles son: {tables}")
        
        conn.close()
        
    except Exception as e:
        print(f"   ❌ Error al verificar base de datos: {e}")

# 5. Resumen y siguientes pasos
print_section("RESUMEN Y SIGUIENTES PASOS")

all_ok = db_exists and len(missing_packages) == 0

if all_ok:
    print("\n✅ ¡TODO LISTO! Puedes ejecutar el dashboard.")
    print("\n🚀 COMANDO PARA EJECUTAR:")
    print("   streamlit run dashboard.py")
    print("\n📌 El dashboard se abrirá automáticamente en:")
    print("   http://localhost:8501")
    
else:
    print("\n❌ ACCIONES NECESARIAS:\n")
    
    if not db_exists:
        print("1. 📁 Crear la estructura de carpetas:")
        print("   mkdir -p data/raw")
        print("\n2. 📥 Colocar el archivo datos.db en:")
        print(f"   {db_path.absolute()}")
    
    if missing_packages:
        print("\n3. 📦 Instalar librerías faltantes:")
        print(f"   pip install {' '.join(missing_packages)}")
    
    print("\n4. 🔄 Ejecutar este diagnóstico nuevamente:")
    print("   python diagnostico.py")

print("\n" + "=" * 70)
print("  FIN DEL DIAGNÓSTICO")
print("=" * 70 + "\n")

# Información adicional
if db_exists:
    print("💡 TIPS:")
    print("   • Si el dashboard se ve en blanco, revisa la terminal para ver errores")
    print("   • Presiona Ctrl+C en la terminal para detener el dashboard")
    print("   • Si cambias el código, Streamlit se recarga automáticamente")
    print("   • Usa los filtros del sidebar para explorar diferentes vistas")