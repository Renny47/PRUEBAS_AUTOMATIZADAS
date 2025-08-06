#!/usr/bin/env python3
"""
Script para ejecutar tests de editar clientes (HU-04)
"""

import subprocess
import sys
import os
import time
import requests
from datetime import datetime

def check_prerequisites():
    """
    Verificar que Flask esté ejecutándose
    """
    print("🔍 Verificando prerrequisitos...")
    
    # Verificar que Flask esté corriendo
    try:
        response = requests.get("http://localhost:5000", timeout=5)
        if response.status_code in [200, 302]:
            print("✅ Flask está ejecutándose correctamente")
            return True
        else:
            print(f"⚠️ Flask responde con código: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Flask no está ejecutándose en http://localhost:5000")
        print("💡 Ejecuta: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error verificando Flask: {e}")
        return False

def create_directories():
    """
    Crear directorios necesarios
    """
    directories = [
        "tests/test_editar_clientes/captures",
        "tests/test_editar_clientes/reports"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Directorio creado: {directory}")

def run_tests():
    """
    Ejecutar los tests de editar clientes
    """
    print("🚀 Ejecutando tests de editar clientes (HU-04)...")
    
    # Configurar pytest
    test_file = "tests/test_editar_clientes/test_editar_clientes.py"
    html_report = "tests/test_editar_clientes/reports/editar_clientes_test_report.html"
    junit_report = "tests/test_editar_clientes/reports/editar_clientes_test_report.xml"
    
    # Comando pytest
    cmd = [
        "python", "-m", "pytest",
        test_file,
        "-v",  # Verbose
        "-s",  # Show output
        f"--html={html_report}",
        f"--junitxml={junit_report}",
        "--self-contained-html"
    ]
    
    print(f"📋 Comando: {' '.join(cmd)}")
    
    try:
        # Ejecutar tests
        result = subprocess.run(cmd, capture_output=False, text=True)
        
        if result.returncode == 0:
            print("✅ Tests de editar clientes completados exitosamente")
        else:
            print(f"⚠️ Tests de editar clientes completados con código: {result.returncode}")
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ Error ejecutando tests: {e}")
        return False

def show_results():
    """
    Mostrar resultados de los tests
    """
    print("\n📊 RESULTADOS DE TESTS DE EDITAR CLIENTES (HU-04)")
    print("=" * 50)
    
    # Verificar archivos generados
    html_report = "tests/test_editar_clientes/reports/editar_clientes_test_report.html"
    junit_report = "tests/test_editar_clientes/reports/editar_clientes_test_report.xml"
    
    if os.path.exists(html_report):
        size = os.path.getsize(html_report)
        print(f"📄 Reporte HTML: {html_report} ({size} bytes)")
    else:
        print("❌ Reporte HTML no encontrado")
    
    if os.path.exists(junit_report):
        size = os.path.getsize(junit_report)
        print(f"📄 Reporte JUnit: {junit_report} ({size} bytes)")
    else:
        print("❌ Reporte JUnit no encontrado")
    
    # Listar capturas
    captures_dir = "tests/test_editar_clientes/captures"
    if os.path.exists(captures_dir):
        captures = [f for f in os.listdir(captures_dir) if f.endswith('.png')]
        print(f"📸 Capturas generadas: {len(captures)}")
        for capture in captures[:5]:  # Mostrar solo las primeras 5
            size = os.path.getsize(os.path.join(captures_dir, capture))
            print(f"   - {capture} ({size} bytes)")
        if len(captures) > 5:
            print(f"   ... y {len(captures) - 5} más")
    else:
        print("❌ Directorio de capturas no encontrado")

def main():
    """
    Función principal
    """
    print("🎯 TESTS DE EDITAR CLIENTES - HU-04")
    print("=" * 40)
    print(f"⏰ Iniciado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Verificar prerrequisitos
    if not check_prerequisites():
        print("❌ Prerrequisitos no cumplidos")
        sys.exit(1)
    
    # Crear directorios
    create_directories()
    
    # Ejecutar tests
    success = run_tests()
    
    # Mostrar resultados
    show_results()
    
    print("\n" + "=" * 40)
    if success:
        print("✅ Tests de editar clientes completados exitosamente")
    else:
        print("⚠️ Tests de editar clientes completados con advertencias")
    
    print(f"⏰ Finalizado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main() 