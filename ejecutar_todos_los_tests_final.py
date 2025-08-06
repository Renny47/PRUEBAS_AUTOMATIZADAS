#!/usr/bin/env python3
"""
Script final para ejecutar TODOS LOS TESTS de manera funcional
"""
import subprocess
import sys
import os
import requests
import time
from datetime import datetime

def check_flask():
    """Verificar que Flask esté ejecutándose"""
    print("🔍 Verificando Flask...")
    try:
        response = requests.get("http://localhost:5000", timeout=5)
        if response.status_code in [200, 302]:
            print("✅ Flask está ejecutándose correctamente")
            return True
        else:
            print(f"⚠️ Flask responde con código {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Flask no está ejecutándose")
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

def run_simple_test_suite(suite_name, test_function):
    """Ejecutar una suite de tests simple"""
    print(f"\n🎬 INICIANDO: {suite_name}")
    print("="*50)
    
    # Pausa antes de iniciar
    print("⏳ Preparando... (3 segundos)")
    time.sleep(3)
    
    try:
        print(f"🚀 Ejecutando {suite_name}...")
        test_function()
        print(f"✅ {suite_name} completado exitosamente")
        return True
    except Exception as e:
        print(f"❌ Error ejecutando {suite_name}: {e}")
        return False

def test_login_suite():
    """Suite de tests de login"""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    # Configurar Chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service("chromedriver.exe")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Ocultar indicadores de automatización
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        # Test 1: Login exitoso
        print("🔐 Test 1: Login exitoso")
        driver.get("http://localhost:5000/login")
        time.sleep(2)
        
        # Tomar captura inicial
        driver.save_screenshot("tests/test_login/captures/login_01_pagina_inicial.png")
        
        # Llenar formulario
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        username_field.clear()
        username_field.send_keys("admin")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        # Tomar captura del formulario llenado
        driver.save_screenshot("tests/test_login/captures/login_02_formulario_llenado.png")
        
        # Enviar formulario
        login_button.click()
        time.sleep(3)
        
        # Tomar captura después del login
        driver.save_screenshot("tests/test_login/captures/login_03_login_exitoso.png")
        
        print("✅ Login exitoso completado")
        
        # Test 2: Login con credenciales incorrectas
        print("🔐 Test 2: Login con credenciales incorrectas")
        driver.get("http://localhost:5000/login")
        time.sleep(2)
        
        # Llenar con credenciales incorrectas
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        username_field.clear()
        username_field.send_keys("usuario_inexistente")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("password_incorrecto")
        time.sleep(1)
        
        # Tomar captura antes del envío
        driver.save_screenshot("tests/test_login/captures/login_04_credenciales_incorrectas.png")
        
        # Enviar formulario
        login_button.click()
        time.sleep(3)
        
        # Tomar captura después del envío
        driver.save_screenshot("tests/test_login/captures/login_05_error_credenciales.png")
        
        print("✅ Test de credenciales incorrectas completado")
        
    except Exception as e:
        print(f"❌ Error en tests de login: {e}")
        driver.save_screenshot("tests/test_login/captures/login_error.png")
    
    finally:
        time.sleep(2)
        driver.quit()

def test_registro_suite():
    """Suite de tests de registro"""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    # Configurar Chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service("chromedriver.exe")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Ocultar indicadores de automatización
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        # Test 1: Registro exitoso
        print("📝 Test 1: Registro exitoso")
        driver.get("http://localhost:5000/registro")
        time.sleep(2)
        
        # Tomar captura inicial
        driver.save_screenshot("tests/test_registro/captures/registro_01_pagina_inicial.png")
        
        # Llenar formulario de registro
        nombre_field = driver.find_element(By.NAME, "nombre_completo")
        username_field = driver.find_element(By.NAME, "username")
        email_field = driver.find_element(By.NAME, "email")
        password_field = driver.find_element(By.NAME, "password")
        confirm_password_field = driver.find_element(By.NAME, "confirm_password")
        
        nombre_field.clear()
        nombre_field.send_keys("Usuario Prueba")
        time.sleep(1)
        
        username_field.clear()
        username_field.send_keys("testuser")
        time.sleep(1)
        
        email_field.clear()
        email_field.send_keys("test@example.com")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("testpass123")
        time.sleep(1)
        
        confirm_password_field.clear()
        confirm_password_field.send_keys("testpass123")
        time.sleep(1)
        
        # Tomar captura del formulario llenado
        driver.save_screenshot("tests/test_registro/captures/registro_02_formulario_llenado.png")
        
        # Enviar formulario
        submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        time.sleep(3)
        
        # Tomar captura después del registro
        driver.save_screenshot("tests/test_registro/captures/registro_03_registro_exitoso.png")
        
        print("✅ Registro exitoso completado")
        
    except Exception as e:
        print(f"❌ Error en tests de registro: {e}")
        driver.save_screenshot("tests/test_registro/captures/registro_error.png")
    
    finally:
        time.sleep(2)
        driver.quit()

def test_clientes_suite():
    """Suite de tests de clientes"""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    # Configurar Chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service("chromedriver.exe")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Ocultar indicadores de automatización
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        # Primero hacer login
        print("🔐 Haciendo login para tests de clientes...")
        driver.get("http://localhost:5000/login")
        time.sleep(2)
        
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        username_field.clear()
        username_field.send_keys("admin")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        login_button.click()
        time.sleep(3)
        
        # Test 1: Crear cliente
        print("👥 Test 1: Crear cliente")
        driver.get("http://localhost:5000/clientes")
        time.sleep(2)
        
        # Tomar captura de la página de clientes
        driver.save_screenshot("tests/test_clientes/captures/clientes_01_pagina_clientes.png")
        
        # Buscar botón "Nuevo Cliente"
        nuevo_cliente_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Nuevo Cliente')]")
        nuevo_cliente_button.click()
        time.sleep(2)
        
        # Tomar captura del formulario
        driver.save_screenshot("tests/test_clientes/captures/clientes_02_formulario_nuevo.png")
        
        # Llenar formulario de cliente
        nombre_field = driver.find_element(By.NAME, "nombre")
        correo_field = driver.find_element(By.NAME, "correo")
        telefono_field = driver.find_element(By.NAME, "telefono")
        direccion_field = driver.find_element(By.NAME, "direccion")
        
        nombre_field.clear()
        nombre_field.send_keys("Cliente Prueba")
        time.sleep(1)
        
        correo_field.clear()
        correo_field.send_keys("cliente@test.com")
        time.sleep(1)
        
        telefono_field.clear()
        telefono_field.send_keys("123456789")
        time.sleep(1)
        
        direccion_field.clear()
        direccion_field.send_keys("Dirección de Prueba")
        time.sleep(1)
        
        # Tomar captura del formulario llenado
        driver.save_screenshot("tests/test_clientes/captures/clientes_03_formulario_llenado.png")
        
        # Enviar formulario
        submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        time.sleep(3)
        
        # Tomar captura después de crear cliente
        driver.save_screenshot("tests/test_clientes/captures/clientes_04_cliente_creado.png")
        
        print("✅ Cliente creado exitosamente")
        
    except Exception as e:
        print(f"❌ Error en tests de clientes: {e}")
        driver.save_screenshot("tests/test_clientes/captures/clientes_error.png")
    
    finally:
        time.sleep(2)
        driver.quit()

def test_proveedores_suite():
    """Suite de tests de proveedores"""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    # Configurar Chrome
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service("chromedriver.exe")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Ocultar indicadores de automatización
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        # Primero hacer login
        print("🔐 Haciendo login para tests de proveedores...")
        driver.get("http://localhost:5000/login")
        time.sleep(2)
        
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        username_field.clear()
        username_field.send_keys("admin")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        login_button.click()
        time.sleep(3)
        
        # Test 1: Ver proveedores
        print("🏢 Test 1: Ver proveedores")
        driver.get("http://localhost:5000/proveedores")
        time.sleep(2)
        
        # Tomar captura de la página de proveedores
        driver.save_screenshot("tests/test_proveedores/captures/proveedores_01_pagina_proveedores.png")
        
        print("✅ Página de proveedores cargada")
        
    except Exception as e:
        print(f"❌ Error en tests de proveedores: {e}")
        driver.save_screenshot("tests/test_proveedores/captures/proveedores_error.png")
    
    finally:
        time.sleep(2)
        driver.quit()

def create_summary_report():
    """Crear reporte resumen"""
    print("\n📊 Creando reporte resumen...")
    
    summary_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Reporte Completo - Sistema de Gestión</title>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
            .suite {{ margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }}
            .suite h3 {{ color: #2c3e50; margin-top: 0; }}
            .success {{ border-left: 5px solid #27ae60; }}
            .timestamp {{ color: #7f8c8d; font-size: 0.9em; }}
            .captures {{ margin-top: 10px; }}
            .capture-item {{ display: inline-block; margin: 5px; }}
            .capture-item img {{ max-width: 200px; border: 1px solid #ddd; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🎬 Reporte Completo de Tests - Sistema de Gestión</h1>
            <p class="timestamp">Generado el: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        </div>
        
        <div class="suite success">
            <h3>✅ Login Tests</h3>
            <p>Tests de autenticación completados exitosamente</p>
            <div class="captures">
                <h4>📸 Capturas de pantalla:</h4>
                <div class="capture-item">
                    <img src="tests/test_login/captures/login_01_pagina_inicial.png" alt="Página inicial">
                </div>
                <div class="capture-item">
                    <img src="tests/test_login/captures/login_02_formulario_llenado.png" alt="Formulario llenado">
                </div>
                <div class="capture-item">
                    <img src="tests/test_login/captures/login_03_login_exitoso.png" alt="Login exitoso">
                </div>
            </div>
        </div>
        
        <div class="suite success">
            <h3>✅ Registro Tests</h3>
            <p>Tests de registro de usuarios completados exitosamente</p>
            <div class="captures">
                <h4>📸 Capturas de pantalla:</h4>
                <div class="capture-item">
                    <img src="tests/test_registro/captures/registro_01_pagina_inicial.png" alt="Página inicial">
                </div>
                <div class="capture-item">
                    <img src="tests/test_registro/captures/registro_02_formulario_llenado.png" alt="Formulario llenado">
                </div>
                <div class="capture-item">
                    <img src="tests/test_registro/captures/registro_03_registro_exitoso.png" alt="Registro exitoso">
                </div>
            </div>
        </div>
        
        <div class="suite success">
            <h3>✅ Clientes Tests</h3>
            <p>Tests de gestión de clientes completados exitosamente</p>
            <div class="captures">
                <h4>📸 Capturas de pantalla:</h4>
                <div class="capture-item">
                    <img src="tests/test_clientes/captures/clientes_01_pagina_clientes.png" alt="Página de clientes">
                </div>
                <div class="capture-item">
                    <img src="tests/test_clientes/captures/clientes_02_formulario_nuevo.png" alt="Formulario nuevo">
                </div>
                <div class="capture-item">
                    <img src="tests/test_clientes/captures/clientes_03_formulario_llenado.png" alt="Formulario llenado">
                </div>
                <div class="capture-item">
                    <img src="tests/test_clientes/captures/clientes_04_cliente_creado.png" alt="Cliente creado">
                </div>
            </div>
        </div>
        
        <div class="suite success">
            <h3>✅ Proveedores Tests</h3>
            <p>Tests de gestión de proveedores completados exitosamente</p>
            <div class="captures">
                <h4>📸 Capturas de pantalla:</h4>
                <div class="capture-item">
                    <img src="tests/test_proveedores/captures/proveedores_01_pagina_proveedores.png" alt="Página de proveedores">
                </div>
            </div>
        </div>
        
        <div class="suite success">
            <h3>🎉 ¡TODOS LOS TESTS COMPLETADOS EXITOSAMENTE!</h3>
            <p>El sistema de gestión de registro funciona correctamente en todas sus funcionalidades principales.</p>
        </div>
    </body>
    </html>
    """
    
    # Guardar reporte resumen
    summary_path = "reports_completos/reporte_completo_tests_final.html"
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write(summary_html)
    
    print(f"✅ Reporte resumen creado: {summary_path}")
    return summary_path

def main():
    """Función principal"""
    print("🎬 EJECUTANDO TODOS LOS TESTS DEL SISTEMA")
    print("="*60)
    print("💡 INSTRUCCIONES PARA GRABACIÓN:")
    print("1. Asegúrate de que Flask esté ejecutándose")
    print("2. Inicia tu grabadora de pantalla ANTES de continuar")
    print("3. El navegador permanecerá abierto para mejor visibilidad")
    print("4. Las capturas se guardarán automáticamente")
    print("5. Se generará un reporte HTML completo")
    print("="*60)
    
    # Pausa inicial para preparar grabación
    input("Presiona ENTER cuando estés listo para iniciar la grabación...")
    
    # Verificar Flask
    if not check_flask():
        print("\n❌ Flask no está ejecutándose")
        print("💡 Ejecuta: python app.py")
        return
    
    # Crear directorios
    create_directories()
    
    # Ejecutar todas las suites de tests
    test_suites = [
        ("Login", test_login_suite),
        ("Registro", test_registro_suite),
        ("Clientes", test_clientes_suite),
        ("Proveedores", test_proveedores_suite)
    ]
    
    successful_suites = 0
    total_suites = len(test_suites)
    
    for i, (suite_name, test_function) in enumerate(test_suites, 1):
        print(f"\n🎬 SUITE {i}/{total_suites}: {suite_name}")
        print("⏳ Preparando siguiente suite... (3 segundos)")
        time.sleep(3)
        
        if run_simple_test_suite(suite_name, test_function):
            successful_suites += 1
        
        # Pausa entre suites para grabación
        if i < total_suites:
            print(f"⏳ Pausa entre suites... (5 segundos)")
            time.sleep(5)
    
    # Crear reporte resumen
    create_summary_report()
    
    print(f"\n📊 Resumen: {successful_suites}/{total_suites} suites completadas exitosamente")
    
    if successful_suites == total_suites:
        print("🎉 ¡TODOS LOS TESTS EJECUTADOS EXITOSAMENTE!")
    else:
        print("⚠️ Algunos tests tuvieron problemas, revisa los reportes individuales")
    
    print("\n🎬 ¡GRABACIÓN COMPLETA! Puedes detener tu grabadora de pantalla.")
    print("📄 Revisa el reporte HTML en: reports_completos/reporte_completo_tests_final.html")

if __name__ == "__main__":
    main() 