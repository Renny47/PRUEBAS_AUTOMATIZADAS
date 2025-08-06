#!/usr/bin/env python3
"""
Script para verificar que todo esté configurado correctamente
"""
import requests
import subprocess
import time
import os

def check_flask():
    """Verificar si Flask está ejecutándose"""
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

def start_flask():
    """Iniciar Flask"""
    print("🚀 Iniciando Flask...")
    try:
        # Iniciar Flask en una nueva ventana
        subprocess.Popen(
            ["python", "app.py"],
            creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0
        )
        
        # Esperar a que Flask esté listo
        print("⏳ Esperando a que Flask esté listo...")
        for i in range(30):
            if check_flask():
                return True
            time.sleep(1)
            print(f"⏳ Esperando... ({i+1}/30)")
        
        print("❌ Flask no se inició correctamente")
        return False
        
    except Exception as e:
        print(f"❌ Error iniciando Flask: {e}")
        return False

def test_simple_browser():
    """Hacer una prueba simple del navegador"""
    print("\n🌐 Probando navegador...")
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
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
        
        print("✅ Navegador funcionando correctamente")
        print("📸 Tomando captura de prueba...")
        
        # Tomar captura
        screenshot_path = "test_screenshot.png"
        driver.save_screenshot(screenshot_path)
        
        if os.path.exists(screenshot_path):
            size = os.path.getsize(screenshot_path)
            print(f"✅ Captura guardada: {screenshot_path} ({size} bytes)")
            if size > 10000:  # Más de 10KB
                print("✅ Captura válida (no está en blanco)")
            else:
                print("⚠️ Captura muy pequeña, podría estar en blanco")
        else:
            print("❌ No se pudo guardar la captura")
        
        # Cerrar navegador
        time.sleep(2)
        driver.quit()
        
        return True
        
    except Exception as e:
        print(f"❌ Error probando navegador: {e}")
        return False

def main():
    """Función principal"""
    print("🔧 VERIFICACIÓN DE CONFIGURACIÓN")
    print("="*40)
    
    # Verificar Flask
    if not check_flask():
        print("\n💡 Intentando iniciar Flask automáticamente...")
        if not start_flask():
            print("\n❌ No se pudo iniciar Flask automáticamente")
            print("💡 Ejecuta manualmente: python app.py")
            return
    
    # Probar navegador
    if test_simple_browser():
        print("\n✅ Todo está configurado correctamente")
        print("🎬 Puedes ejecutar: python ejecutar_tests_grabacion_mejorado.py")
    else:
        print("\n❌ Hay problemas con la configuración")
        print("💡 Revisa los errores anteriores")

if __name__ == "__main__":
    main() 