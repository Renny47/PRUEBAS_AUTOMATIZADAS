#!/usr/bin/env python3
"""
Script de diagnóstico para identificar problemas con tests
"""
import requests
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_flask_connection():
    """Probar conexión a Flask"""
    print("🔍 Probando conexión a Flask...")
    try:
        response = requests.get("http://localhost:5000", timeout=5)
        print(f"✅ Flask responde: {response.status_code}")
        print(f"📄 Contenido: {response.text[:200]}...")
        return True
    except Exception as e:
        print(f"❌ Error conectando a Flask: {e}")
        return False

def test_browser_simple():
    """Probar navegador simple"""
    print("\n🌐 Probando navegador simple...")
    try:
        # Configurar Chrome
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        service = Service("chromedriver.exe")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Ocultar indicadores de automatización
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("🌐 Abriendo navegador...")
        driver.get("http://localhost:5000")
        
        # Esperar a que cargue la página
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        print("✅ Página cargada correctamente")
        print(f"📄 Título: {driver.title}")
        print(f"🌐 URL actual: {driver.current_url}")
        
        # Tomar captura
        screenshot_path = "diagnostico_screenshot.png"
        driver.save_screenshot(screenshot_path)
        
        import os
        if os.path.exists(screenshot_path):
            size = os.path.getsize(screenshot_path)
            print(f"📸 Captura guardada: {screenshot_path} ({size} bytes)")
            if size > 10000:
                print("✅ Captura válida")
            else:
                print("⚠️ Captura muy pequeña")
        else:
            print("❌ No se pudo guardar la captura")
        
        # Cerrar navegador
        time.sleep(2)
        driver.quit()
        
        return True
        
    except Exception as e:
        print(f"❌ Error probando navegador: {e}")
        return False

def test_login_page():
    """Probar página de login específicamente"""
    print("\n🔐 Probando página de login...")
    try:
        # Configurar Chrome
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        service = Service("chromedriver.exe")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Ocultar indicadores de automatización
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("🌐 Abriendo página de login...")
        driver.get("http://localhost:5000/login")
        
        # Esperar a que cargue la página
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        print("✅ Página de login cargada")
        print(f"📄 Título: {driver.title}")
        print(f"🌐 URL actual: {driver.current_url}")
        
        # Buscar elementos del formulario
        try:
            username_field = driver.find_element(By.ID, "username")
            print("✅ Campo username encontrado")
        except:
            print("❌ Campo username NO encontrado")
        
        try:
            password_field = driver.find_element(By.ID, "password")
            print("✅ Campo password encontrado")
        except:
            print("❌ Campo password NO encontrado")
        
        try:
            login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
            print("✅ Botón login encontrado")
        except:
            print("❌ Botón login NO encontrado")
        
        # Tomar captura
        screenshot_path = "login_diagnostico.png"
        driver.save_screenshot(screenshot_path)
        
        import os
        if os.path.exists(screenshot_path):
            size = os.path.getsize(screenshot_path)
            print(f"📸 Captura login guardada: {screenshot_path} ({size} bytes)")
        else:
            print("❌ No se pudo guardar la captura de login")
        
        # Cerrar navegador
        time.sleep(2)
        driver.quit()
        
        return True
        
    except Exception as e:
        print(f"❌ Error probando página de login: {e}")
        return False

def main():
    """Función principal de diagnóstico"""
    print("🔧 DIAGNÓSTICO DE PROBLEMAS")
    print("="*40)
    
    # Probar Flask
    flask_ok = test_flask_connection()
    
    if flask_ok:
        # Probar navegador simple
        browser_ok = test_browser_simple()
        
        if browser_ok:
            # Probar página de login
            login_ok = test_login_page()
            
            if login_ok:
                print("\n✅ Todo funciona correctamente")
                print("💡 El problema puede estar en los tests específicos")
            else:
                print("\n❌ Problema con la página de login")
        else:
            print("\n❌ Problema con el navegador")
    else:
        print("\n❌ Problema con Flask")
        print("💡 Ejecuta: python app.py")

if __name__ == "__main__":
    main() 