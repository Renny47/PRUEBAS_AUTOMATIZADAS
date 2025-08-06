#!/usr/bin/env python3
"""
🎯 Script para ejecutar tests de HU-01: Login
Genera reportes HTML y capturas automáticas
"""

import subprocess
import os
import sys
import time
import datetime

def check_flask_running():
    """
    Verificar que Flask esté ejecutándose
    """
    try:
        import requests
        response = requests.get("http://localhost:5000", timeout=5)
        if response.status_code in [200, 302]:
            print("✅ Flask está ejecutándose correctamente")
            return True
        else:
            print(f"⚠️ Flask responde con código: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Flask no está ejecutándose")
        print("💡 Ejecuta: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error verificando Flask: {e}")
        return False

def create_login_report():
    """
    Crear reporte HTML específico para login
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = "tests/test_login/reports"
    os.makedirs(report_dir, exist_ok=True)
    
    report_file = f"{report_dir}/login_test_report_{timestamp}.html"
    junit_file = f"{report_dir}/login_test_junit_{timestamp}.xml"
    
    return report_file, junit_file

def run_login_tests():
    """
    Ejecutar tests de login con reportes
    """
    print("🚀 Iniciando tests de HU-01: Login")
    print("=" * 50)
    
    # Verificar Flask
    if not check_flask_running():
        return False
    
    # Crear reportes
    report_file, junit_file = create_login_report()
    
    # Comando para ejecutar tests
    cmd = [
        "python", "-m", "pytest",
        "tests/test_login/test_login.py",
        "-v",  # Verbose
        "-s",  # Mostrar prints
        f"--html={report_file}",
        f"--junitxml={junit_file}",
        "--self-contained-html",  # HTML independiente
        "--capture=no"  # Mostrar output
    ]
    
    print(f"📋 Ejecutando: {' '.join(cmd)}")
    print(f"📊 Reporte HTML: {report_file}")
    print(f"📊 Reporte JUnit: {junit_file}")
    print("=" * 50)
    
    try:
        # Ejecutar tests
        result = subprocess.run(cmd, capture_output=False, text=True)
        
        print("=" * 50)
        if result.returncode == 0:
            print("✅ Todos los tests de login pasaron")
        else:
            print("❌ Algunos tests de login fallaron")
        
        print(f"📊 Reportes generados:")
        print(f"   - HTML: {report_file}")
        print(f"   - JUnit: {junit_file}")
        print(f"   - Capturas: tests/test_login/captures/")
        
        return True
        
    except Exception as e:
        print(f"❌ Error ejecutando tests: {e}")
        return False

def main():
    """
    Función principal
    """
    print("🎯 HU-01: Como usuario quiero iniciar sesión")
    print("=" * 60)
    
    # Ejecutar tests
    success = run_login_tests()
    
    if success:
        print("\n🎉 Tests de login completados exitosamente!")
        print("📁 Revisa los reportes en: tests/test_login/reports/")
        print("📸 Revisa las capturas en: tests/test_login/captures/")
    else:
        print("\n❌ Error en los tests de login")
        sys.exit(1)

if __name__ == "__main__":
    main() 