#!/usr/bin/env python3
"""
Script para ejecutar los tests con reportes HTML y capturas de pantalla
"""

import subprocess
import sys
import time
import os
import datetime

def check_prerequisites():
    """Verificar que todos los prerequisitos estén listos"""
    print("=== Verificando Prerequisitos ===\n")
    
    # Verificar ChromeDriver
    if not os.path.exists("chromedriver.exe"):
        print("❌ ChromeDriver no encontrado.")
        print("Ejecuta: python download_chromedriver.py")
        return False
    print("✅ ChromeDriver encontrado")
    
    # Verificar que Flask esté ejecutándose
    try:
        import requests
        response = requests.get("http://localhost:5000", timeout=5)
        if response.status_code in [200, 302]:  # 302 es redirección a login
            print("✅ Flask está ejecutándose")
        else:
            print("❌ Flask no responde correctamente")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Flask no está ejecutándose")
        print("Ejecuta: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error verificando Flask: {e}")
        return False
    
    return True

def run_test_suite(suite_name, test_file, report_dir):
    """Ejecutar una suite de tests específica con reportes"""
    print(f"\n=== Ejecutando {suite_name} ===")
    
    # Crear directorio para reportes
    suite_report_dir = os.path.join(report_dir, suite_name.lower().replace(" ", "_"))
    os.makedirs(suite_report_dir, exist_ok=True)
    
    # Comando para ejecutar tests con reporte HTML
    cmd = [
        sys.executable, "-m", "pytest", 
        f"tests/{test_file}", 
        "-v", 
        "--tb=short",
        f"--html={os.path.join(suite_report_dir, 'report.html')}",
        "--self-contained-html",
        f"--junitxml={os.path.join(suite_report_dir, 'junit.xml')}"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ {suite_name} - TODOS LOS TESTS PASARON")
            print(f"📊 Reporte HTML: {os.path.join(suite_report_dir, 'report.html')}")
            return True
        else:
            print(f"❌ {suite_name} - ALGUNOS TESTS FALLARON")
            print(f"📊 Reporte HTML: {os.path.join(suite_report_dir, 'report.html')}")
            print(result.stdout)
            return False
            
    except Exception as e:
        print(f"❌ Error ejecutando {suite_name}: {e}")
        return False

def create_summary_report(report_dir, results):
    """Crear un reporte resumen"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    summary_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Resumen de Tests - Sistema de Gestión de Registro</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; }}
            .suite {{ margin: 10px 0; padding: 15px; border-radius: 5px; }}
            .passed {{ background-color: #d4edda; border: 1px solid #c3e6cb; color: #155724; }}
            .failed {{ background-color: #f8d7da; border: 1px solid #f5c6cb; color: #721c24; }}
            .status {{ font-weight: bold; }}
            .timestamp {{ color: #666; font-size: 14px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🎯 Resumen de Tests - Sistema de Gestión de Registro</h1>
            <p class="timestamp">Generado el: {timestamp}</p>
        </div>
        
        <h2>📊 Resultados por Suite</h2>
    """
    
    passed = 0
    total = len(results)
    
    for suite_name, success in results.items():
        status_class = "passed" if success else "failed"
        status_icon = "✅" if success else "❌"
        status_text = "PASÓ" if success else "FALLÓ"
        passed += 1 if success else 0
        
        summary_html += f"""
        <div class="suite {status_class}">
            <h3>{status_icon} {suite_name}</h3>
            <p class="status">Estado: {status_text}</p>
        </div>
        """
    
    summary_html += f"""
        <h2>📈 Estadísticas Generales</h2>
        <p><strong>Total de Suites:</strong> {total}</p>
        <p><strong>Suites Exitosas:</strong> {passed}</p>
        <p><strong>Suites Fallidas:</strong> {total - passed}</p>
        <p><strong>Porcentaje de Éxito:</strong> {(passed/total)*100:.1f}%</p>
        
        <h2>📁 Reportes Detallados</h2>
        <p>Los reportes detallados se encuentran en las carpetas individuales dentro de: <code>{report_dir}</code></p>
        
        <h2>📸 Capturas de Pantalla</h2>
        <p>Las capturas de pantalla se guardan automáticamente en carpetas con timestamp para cada ejecución.</p>
        
        <div style="margin-top: 30px; padding: 15px; background-color: #f8f9fa; border-radius: 5px;">
            <h3>🎯 Tipos de Pruebas Incluidas</h3>
            <ul>
                <li><strong>🟢 Camino Feliz:</strong> Flujos exitosos normales</li>
                <li><strong>🔴 Pruebas Negativas:</strong> Casos de error y validación</li>
                <li><strong>🟡 Pruebas de Límites:</strong> Valores extremos y casos borde</li>
            </ul>
        </div>
    </body>
    </html>
    """
    
    # Guardar reporte resumen
    summary_file = os.path.join(report_dir, "summary.html")
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write(summary_html)
    
    return summary_file

def main():
    print("=== Sistema de Gestión de Registro - Ejecutor de Tests con Reportes ===\n")
    
    # Verificar prerequisitos
    if not check_prerequisites():
        print("\n❌ Prerequisitos no cumplidos. Por favor, soluciona los problemas antes de continuar.")
        sys.exit(1)
    
    print("\n✅ Todos los prerequisitos están listos!")
    
    # Crear directorio para reportes
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = f"test_reports_{timestamp}"
    os.makedirs(report_dir, exist_ok=True)
    
    print(f"\n📁 Los reportes se guardarán en: {report_dir}")
    
    # Definir las suites de tests
    test_suites = [
        ("Tests de Login", "test_login_completo.py"),
        ("Tests de Registro", "test_registro_completo.py"),
        ("Tests de Clientes", "test_clientes_completo.py"),
        ("Tests de Proveedores", "test_proveedores_completo.py")
    ]
    
    # Ejecutar cada suite
    results = {}
    for suite_name, test_file in test_suites:
        success = run_test_suite(suite_name, test_file, report_dir)
        results[suite_name] = success
        time.sleep(2)  # Pausa entre suites
    
    # Crear reporte resumen
    summary_file = create_summary_report(report_dir, results)
    
    # Mostrar resumen
    print("\n" + "="*60)
    print("📊 RESUMEN DE TESTS")
    print("="*60)
    
    passed = sum(1 for success in results.values() if success)
    total = len(results)
    
    for suite_name, success in results.items():
        status = "✅ PASÓ" if success else "❌ FALLÓ"
        print(f"{suite_name}: {status}")
    
    print(f"\n📈 Total: {passed}/{total} suites pasaron")
    print(f"📁 Reporte resumen: {summary_file}")
    
    if passed == total:
        print("\n🎉 ¡TODOS LOS TESTS PASARON EXITOSAMENTE!")
        print("El sistema está funcionando correctamente.")
    else:
        print(f"\n⚠️  {total - passed} suite(s) fallaron.")
        print("Revisa los reportes HTML para más detalles.")
    
    print(f"\n📂 Reportes disponibles en: {report_dir}")
    print("📸 Capturas de pantalla incluidas en los reportes")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 