#!/usr/bin/env python3
"""
Script para ejecutar los tests del sistema de gestión de registro
"""

import subprocess
import sys
import time
import os

def check_flask_running():
    """Verifica si Flask está ejecutándose"""
    try:
        import requests
        response = requests.get("http://localhost:5000", timeout=5)
        return response.status_code == 200
    except:
        return False

def start_flask():
    """Inicia Flask en segundo plano"""
    print("Iniciando Flask...")
    try:
        # Iniciar Flask en segundo plano
        subprocess.Popen([sys.executable, "app.py"], 
                        stdout=subprocess.DEVNULL, 
                        stderr=subprocess.DEVNULL)
        
        # Esperar a que Flask esté listo
        for i in range(30):  # Esperar máximo 30 segundos
            if check_flask_running():
                print("✅ Flask iniciado correctamente")
                return True
            time.sleep(1)
        
        print("❌ Flask no se inició correctamente")
        return False
        
    except Exception as e:
        print(f"❌ Error iniciando Flask: {e}")
        return False

def run_tests(test_file=None):
    """Ejecuta los tests"""
    if test_file:
        print(f"Ejecutando tests específicos: {test_file}")
        cmd = [sys.executable, "-m", "pytest", f"tests/{test_file}", "-v", "--maxfail=1"]
    else:
        print("Ejecutando todos los tests...")
        cmd = [sys.executable, "-m", "pytest", "tests", "-v", "--maxfail=1"]
    
    try:
        result = subprocess.run(cmd, capture_output=False)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error ejecutando tests: {e}")
        return False

def main():
    print("=== Ejecutor de Tests - Sistema de Gestión de Registro ===\n")
    
    # Verificar que ChromeDriver esté disponible
    if not os.path.exists("chromedriver.exe"):
        print("❌ ChromeDriver no encontrado.")
        print("Ejecuta primero: python download_chromedriver.py")
        sys.exit(1)
    
    print("✅ ChromeDriver encontrado")
    
    # Verificar si Flask está ejecutándose
    if not check_flask_running():
        print("Flask no está ejecutándose. Iniciando...")
        if not start_flask():
            print("❌ No se pudo iniciar Flask")
            sys.exit(1)
    else:
        print("✅ Flask ya está ejecutándose")
    
    # Menú de opciones
    print("\nOpciones de tests:")
    print("1. Ejecutar todos los tests")
    print("2. Ejecutar tests de login")
    print("3. Ejecutar tests de registro")
    print("4. Ejecutar tests de clientes")
    print("5. Ejecutar tests de proveedores")
    print("6. Salir")
    
    while True:
        try:
            choice = input("\nSelecciona una opción (1-6): ").strip()
            
            if choice == "1":
                success = run_tests()
            elif choice == "2":
                success = run_tests("test_login.py")
            elif choice == "3":
                success = run_tests("test_register.py")
            elif choice == "4":
                success = run_tests("test_client_crud.py")
            elif choice == "5":
                success = run_tests("test_provider_delete.py")
            elif choice == "6":
                print("¡Hasta luego!")
                break
            else:
                print("Opción inválida. Por favor selecciona 1-6.")
                continue
            
            if success:
                print("\n✅ Tests ejecutados exitosamente!")
            else:
                print("\n❌ Algunos tests fallaron.")
            
            break
            
        except KeyboardInterrupt:
            print("\n\nOperación cancelada por el usuario.")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main() 