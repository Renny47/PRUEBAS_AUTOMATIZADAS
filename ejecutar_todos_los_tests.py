#!/usr/bin/env python3
"""
Script maestro para ejecutar TODOS los tests de las HU y generar reportes completos
"""
import subprocess
import sys
import os
import requests
import time
from datetime import datetime

def check_prerequisites():
    """Verificar que Flask esté ejecutándose"""
    print("🔍 Verificando que Flask esté ejecutándose...")
    try:
        response = requests.get("http://localhost:5000", timeout=5)
        if response.status_code in [200, 302]:
            print("✅ Flask está ejecutándose correctamente")
            return True
        else:
            print(f"⚠️ Flask responde con código {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Flask no está ejecutándose. Por favor ejecuta: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error verificando Flask: {e}")
        return False

def create_directories():
    """Crear todos los directorios necesarios"""
    directories = [
        "tests/test_login/captures",
        "tests/test_login/reports",
        "tests/test_registro/captures", 
        "tests/test_registro/reports",
        "tests/test_clientes/captures",
        "tests/test_clientes/reports",
        "tests/test_editar_clientes/captures",
        "tests/test_editar_clientes/reports",
        "tests/test_proveedores/captures",
        "tests/test_proveedores/reports",
        "reports_completos"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Directorio creado: {directory}")

def run_test_suite(suite_name, test_file, report_dir):
    """Ejecutar una suite de tests específica"""
    print(f"\n🚀 Ejecutando {suite_name}...")
    
    html_report = f"{report_dir}/{suite_name.lower()}_test_report.html"
    junit_report = f"{report_dir}/{suite_name.lower()}_test_report.xml"
    
    cmd = [
        "python", "-m", "pytest",
        test_file, "-v", "-s",
        f"--html={html_report}", 
        f"--junitxml={junit_report}", 
        "--self-contained-html"
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print(f"✅ {suite_name} completado exitosamente")
        else:
            print(f"⚠️ {suite_name} completado con advertencias")
        
        # Mostrar salida para debugging
        if result.stdout:
            print(f"📋 Salida de {suite_name}:")
            print(result.stdout)
        
        if result.stderr:
            print(f"⚠️ Errores de {suite_name}:")
            print(result.stderr)
            
        return result.returncode == 0
        
    except subprocess.TimeoutExpired:
        print(f"❌ {suite_name} excedió el tiempo límite")
        return False
    except Exception as e:
        print(f"❌ Error ejecutando {suite_name}: {e}")
        return False

def create_summary_report():
    """Crear reporte resumen de todos los tests"""
    print("\n📊 Creando reporte resumen...")
    
    summary_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Reporte Completo - Sistema de Gestión</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            .header { background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }
            .suite { margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }
            .suite h3 { color: #2c3e50; margin-top: 0; }
            .success { border-left: 5px solid #27ae60; }
            .warning { border-left: 5px solid #f39c12; }
            .error { border-left: 5px solid #e74c3c; }
            .timestamp { color: #7f8c8d; font-size: 0.9em; }
            .captures { margin-top: 10px; }
            .capture-item { display: inline-block; margin: 5px; }
            .capture-item img { max-width: 200px; border: 1px solid #ddd; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🚀 Reporte Completo de Tests - Sistema de Gestión</h1>
            <p class="timestamp">Generado el: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
        </div>
    """
    
    # Agregar cada suite de tests
    test_suites = [
        ("Login", "tests/test_login/reports/login_test_report.html"),
        ("Registro", "tests/test_registro/reports/registro_test_report.html"),
        ("Crear Cliente", "tests/test_clientes/reports/clientes_test_report.html"),
        ("Editar Cliente", "tests/test_editar_clientes/reports/editar_clientes_test_report.html"),
        ("Eliminar Proveedor", "tests/test_proveedores/reports/proveedores_test_report.html")
    ]
    
    for suite_name, report_path in test_suites:
        status_class = "success"
        status_icon = "✅"
        
        if not os.path.exists(report_path):
            status_class = "error"
            status_icon = "❌"
            summary_html += f"""
            <div class="suite {status_class}">
                <h3>{status_icon} {suite_name}</h3>
                <p>Reporte no encontrado: {report_path}</p>
            </div>
            """
        else:
            # Leer el contenido del reporte HTML
            try:
                with open(report_path, 'r', encoding='utf-8') as f:
                    report_content = f.read()
                
                # Extraer información básica del reporte
                if "passed" in report_content.lower():
                    status_class = "success"
                    status_icon = "✅"
                elif "failed" in report_content.lower():
                    status_class = "error"
                    status_icon = "❌"
                else:
                    status_class = "warning"
                    status_icon = "⚠️"
                
                summary_html += f"""
                <div class="suite {status_class}">
                    <h3>{status_icon} {suite_name}</h3>
                    <p><strong>Reporte:</strong> <a href="{report_path}" target="_blank">Ver reporte completo</a></p>
                """
                
                # Agregar capturas de pantalla si existen
                captures_dir = report_path.replace("/reports/", "/captures/").replace("_test_report.html", "")
                if os.path.exists(captures_dir):
                    captures = [f for f in os.listdir(captures_dir) if f.endswith('.png')]
                    if captures:
                        summary_html += '<div class="captures"><h4>📸 Capturas de pantalla:</h4>'
                        for capture in captures[:5]:  # Mostrar solo las primeras 5
                            capture_path = os.path.join(captures_dir, capture)
                            summary_html += f'<div class="capture-item"><img src="{capture_path}" alt="{capture}"></div>'
                        summary_html += '</div>'
                
                summary_html += '</div>'
                
            except Exception as e:
                summary_html += f"""
                <div class="suite error">
                    <h3>❌ {suite_name}</h3>
                    <p>Error leyendo reporte: {e}</p>
                </div>
                """
    
    summary_html += """
    </body>
    </html>
    """
    
    # Guardar reporte resumen
    summary_path = "reports_completos/reporte_completo_tests.html"
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write(summary_html)
    
    print(f"✅ Reporte resumen creado: {summary_path}")
    return summary_path

def show_results():
    """Mostrar resultados finales"""
    print("\n" + "="*60)
    print("🎉 EJECUCIÓN COMPLETA DE TODOS LOS TESTS")
    print("="*60)
    
    print("\n📁 Directorios de reportes:")
    report_dirs = [
        "tests/test_login/reports/",
        "tests/test_registro/reports/",
        "tests/test_clientes/reports/",
        "tests/test_editar_clientes/reports/",
        "tests/test_proveedores/reports/",
        "reports_completos/"
    ]
    
    for report_dir in report_dirs:
        if os.path.exists(report_dir):
            files = [f for f in os.listdir(report_dir) if f.endswith('.html')]
            print(f"  📂 {report_dir}: {len(files)} reportes HTML")
    
    print("\n📸 Directorios de capturas:")
    capture_dirs = [
        "tests/test_login/captures/",
        "tests/test_registro/captures/",
        "tests/test_clientes/captures/",
        "tests/test_editar_clientes/captures/",
        "tests/test_proveedores/captures/"
    ]
    
    for capture_dir in capture_dirs:
        if os.path.exists(capture_dir):
            files = [f for f in os.listdir(capture_dir) if f.endswith('.png')]
            print(f"  📂 {capture_dir}: {len(files)} capturas PNG")
    
    print("\n🔗 Reporte principal:")
    summary_path = "reports_completos/reporte_completo_tests.html"
    if os.path.exists(summary_path):
        print(f"  🌐 {summary_path}")
        print("  💡 Abre este archivo en tu navegador para ver el resumen completo")
    
    print("\n✅ ¡Todos los tests han sido ejecutados y los reportes generados!")

def main():
    """Función principal"""
    print("🚀 INICIANDO EJECUCIÓN COMPLETA DE TODOS LOS TESTS")
    print("="*60)
    
    # Verificar prerrequisitos
    if not check_prerequisites():
        print("\n❌ No se pueden ejecutar los tests sin Flask ejecutándose")
        print("💡 Ejecuta: python app.py")
        return
    
    # Crear directorios
    create_directories()
    
    # Ejecutar todas las suites de tests
    test_suites = [
        ("Login", "tests/test_login/test_login.py", "tests/test_login/reports"),
        ("Registro", "tests/test_registro/test_registro.py", "tests/test_registro/reports"),
        ("Crear Cliente", "tests/test_clientes/test_clientes.py", "tests/test_clientes/reports"),
        ("Editar Cliente", "tests/test_editar_clientes/test_editar_clientes.py", "tests/test_editar_clientes/reports"),
        ("Eliminar Proveedor", "tests/test_proveedores/test_proveedores.py", "tests/test_proveedores/reports")
    ]
    
    successful_suites = 0
    total_suites = len(test_suites)
    
    for suite_name, test_file, report_dir in test_suites:
        if run_test_suite(suite_name, test_file, report_dir):
            successful_suites += 1
        time.sleep(2)  # Pausa entre suites
    
    # Crear reporte resumen
    create_summary_report()
    
    # Mostrar resultados
    show_results()
    
    print(f"\n📊 Resumen: {successful_suites}/{total_suites} suites completadas exitosamente")
    
    if successful_suites == total_suites:
        print("🎉 ¡TODOS LOS TESTS EJECUTADOS EXITOSAMENTE!")
    else:
        print("⚠️ Algunos tests tuvieron problemas, revisa los reportes individuales")

if __name__ == "__main__":
    main() 