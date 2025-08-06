#!/usr/bin/env python3
"""
Test de login simple y funcional
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime

def test_login_simple():
    """
    Test simple de login que funciona
    """
    print("🚀 Iniciando test de login simple...")
    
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
        # Ir a página de login
        print("🌐 Abriendo página de login...")
        driver.get("http://localhost:5000/login")
        
        # Esperar a que cargue la página
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        print("✅ Página cargada")
        
        # Tomar primera captura
        screenshot_path = "test_login_01_pagina_cargada.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura 1 guardada: {screenshot_path}")
        
        # Encontrar elementos del formulario
        print("🔍 Buscando elementos del formulario...")
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        print("✅ Elementos encontrados")
        
        # Llenar formulario
        print("📝 Llenando formulario...")
        username_field.clear()
        username_field.send_keys("admin")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        # Tomar captura del formulario llenado
        screenshot_path = "test_login_02_formulario_llenado.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura 2 guardada: {screenshot_path}")
        
        # Enviar formulario
        print("🚀 Enviando formulario...")
        login_button.click()
        time.sleep(3)
        
        # Tomar captura después del login
        screenshot_path = "test_login_03_despues_login.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura 3 guardada: {screenshot_path}")
        
        # Verificar resultado
        current_url = driver.current_url
        print(f"🌐 URL actual: {current_url}")
        
        if "login" not in current_url:
            print("✅ Login exitoso - Redirigido del login")
        else:
            print("⚠️ Aún en página de login - verificando mensajes...")
            try:
                error_messages = driver.find_elements(By.CLASS_NAME, "alert")
                if error_messages:
                    print(f"⚠️ Mensajes de error encontrados: {len(error_messages)}")
                    for msg in error_messages:
                        print(f"   - {msg.text}")
            except:
                pass
        
        print("✅ Test de login simple completado")
        
    except Exception as e:
        print(f"❌ Error en test: {e}")
        # Tomar captura de error
        screenshot_path = "test_login_error.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura de error guardada: {screenshot_path}")
    
    finally:
        # Cerrar navegador
        print("🔒 Cerrando navegador...")
        time.sleep(2)
        driver.quit()

def test_login_credenciales_incorrectas():
    """
    Test de login con credenciales incorrectas
    """
    print("🚀 Iniciando test de credenciales incorrectas...")
    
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
        # Ir a página de login
        print("🌐 Abriendo página de login...")
        driver.get("http://localhost:5000/login")
        
        # Esperar a que cargue la página
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        # Encontrar elementos del formulario
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con credenciales incorrectas
        print("📝 Llenando formulario con credenciales incorrectas...")
        username_field.clear()
        username_field.send_keys("usuario_inexistente")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("password_incorrecto")
        time.sleep(1)
        
        # Tomar captura antes del envío
        screenshot_path = "test_login_incorrecto_01_formulario.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura guardada: {screenshot_path}")
        
        # Enviar formulario
        print("🚀 Enviando formulario...")
        login_button.click()
        time.sleep(3)
        
        # Tomar captura después del envío
        screenshot_path = "test_login_incorrecto_02_resultado.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura guardada: {screenshot_path}")
        
        # Verificar que seguimos en la página de login
        current_url = driver.current_url
        print(f"🌐 URL actual: {current_url}")
        
        if "login" in current_url:
            print("✅ Correcto - Aún en página de login")
        else:
            print("⚠️ Inesperado - Redirigido del login")
        
        print("✅ Test de credenciales incorrectas completado")
        
    except Exception as e:
        print(f"❌ Error en test: {e}")
        screenshot_path = "test_login_incorrecto_error.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Captura de error guardada: {screenshot_path}")
    
    finally:
        # Cerrar navegador
        print("🔒 Cerrando navegador...")
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    print("🎬 EJECUTANDO TESTS SIMPLES DE LOGIN")
    print("="*50)
    
    # Ejecutar tests
    test_login_simple()
    print("\n" + "="*50)
    test_login_credenciales_incorrectas()
    
    print("\n✅ Todos los tests simples completados")
    print("📸 Revisa las capturas generadas") 