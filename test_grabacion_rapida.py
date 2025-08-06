#!/usr/bin/env python3
"""
Script de prueba rápida para verificar la configuración de grabación
"""
import pytest
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_grabacion_rapida():
    """
    Test rápido para verificar que la configuración de grabación funciona
    """
    print("🎬 Iniciando test de grabación rápida...")
    
    # Configurar opciones de Chrome para grabación
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Configuraciones adicionales para estabilidad
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--allow-running-insecure-content")
    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
    chrome_options.add_argument("--disable-background-timer-throttling")
    chrome_options.add_argument("--disable-backgrounding-occluded-windows")
    chrome_options.add_argument("--disable-renderer-backgrounding")
    
    # Usar ChromeDriver local
    service = Service("chromedriver.exe")
    
    # Crear driver
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(15)
    
    # Maximizar ventana
    driver.maximize_window()
    
    # Configurar script para ocultar indicadores de automatización
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        print("🌐 Navegando a la aplicación...")
        driver.get("http://localhost:5000")
        
        # Pausa para que se vea en la grabación
        print("⏳ Pausa para grabación... (3 segundos)")
        time.sleep(3)
        
        # Verificar que la página cargó
        title = driver.title
        print(f"📄 Título de la página: {title}")
        
        # Tomar captura de pantalla
        print("📸 Tomando captura de pantalla...")
        os.makedirs("test_grabacion", exist_ok=True)
        screenshot_path = "test_grabacion/test_grabacion_rapida.png"
        
        # Esperar a que la página esté completamente cargada
        time.sleep(5)
        
        # Verificar que el documento esté listo
        ready_state = driver.execute_script("return document.readyState")
        print(f"📋 Estado de la página: {ready_state}")
        
        # Forzar un repaint antes de la captura
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)
        
        driver.save_screenshot(screenshot_path)
        
        # Verificar que la imagen se guardó correctamente
        if os.path.exists(screenshot_path):
            size = os.path.getsize(screenshot_path)
            print(f"📸 Captura guardada exitosamente: {screenshot_path} ({size} bytes)")
            
            if size > 100000:
                print("✅ Captura exitosa - archivo tiene contenido")
            else:
                print("⚠️ Captura posiblemente vacía")
        else:
            print("❌ No se pudo guardar la captura")
        
        # Pausa adicional para que se vea en la grabación
        print("⏳ Pausa final para grabación... (2 segundos)")
        time.sleep(2)
        
        print("✅ Test de grabación rápida completado exitosamente")
        
    except Exception as e:
        print(f"❌ Error en test de grabación: {e}")
        raise
    finally:
        # Pausa antes de cerrar para que se vea en la grabación
        print("⏳ Cerrando navegador... (2 segundos)")
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    test_grabacion_rapida() 