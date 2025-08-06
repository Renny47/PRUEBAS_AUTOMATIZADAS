#!/usr/bin/env python3
"""
Script final para ejecutar los tests del sistema de gestión de registro
"""

import subprocess
import sys
import time
import os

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
        if response.status_code == 200:
            print("✅ Flask está ejecutándose")
        else:
            print("❌ Flask no responde correctamente")
            return False
    except:
        print("❌ Flask no está ejecutándose")
        print("Ejecuta: python app.py")
        return False
    
    return True

def run_test_suite(suite_name, test_file):
    """Ejecutar una suite de tests específica"""
    print(f"\n=== Ejecutando {suite_name} ===")
    
    cmd = [sys.executable, "-m", "pytest", f"tests/{test_file}", "-v", "--tb=short"]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ {suite_name} - TODOS LOS TESTS PASARON")
            return True
        else:
            print(f"❌ {suite_name} - ALGUNOS TESTS FALLARON")
            print(result.stdout)
            return False
            
    except Exception as e:
        print(f"❌ Error ejecutando {suite_name}: {e}")
        return False

def main():
    print("=== Sistema de Gestión de Registro - Ejecutor de Tests ===\n")
    
    # Verificar prerequisitos
    if not check_prerequisites():
        print("\n❌ Prerequisitos no cumplidos. Por favor, soluciona los problemas antes de continuar.")
        sys.exit(1)
    
    print("\n✅ Todos los prerequisitos están listos!")
    
    # Definir las suites de tests
    test_suites = [
        ("Tests de Login", "test_login.py"),
        ("Tests de Registro", "test_register.py"),
        ("Tests de Clientes", "test_client_crud.py"),
        ("Tests de Proveedores", "test_provider_delete.py")
    ]
    
    # Ejecutar cada suite
    results = {}
    for suite_name, test_file in test_suites:
        success = run_test_suite(suite_name, test_file)
        results[suite_name] = success
        time.sleep(2)  # Pausa entre suites
    
    # Mostrar resumen
    print("\n" + "="*60)
    print("RESUMEN DE TESTS")
    print("="*60)
    
    passed = sum(1 for success in results.values() if success)
    total = len(results)
    
    for suite_name, success in results.items():
        status = "✅ PASÓ" if success else "❌ FALLÓ"
        print(f"{suite_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} suites pasaron")
    
    if passed == total:
        print("\n🎉 ¡TODOS LOS TESTS PASARON EXITOSAMENTE!")
        print("El sistema está funcionando correctamente.")
    else:
        print(f"\n⚠️  {total - passed} suite(s) fallaron.")
        print("Revisa los errores arriba para más detalles.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 