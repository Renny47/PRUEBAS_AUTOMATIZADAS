import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import os
import datetime

class TestScreenshotDebug:
    """
    Test de debug para diagnosticar capturas en blanco
    """
    
    def test_debug_screenshot_basic(self):
        """
        Debug básico de capturas
        """
        print("🔍 DEBUG: Iniciando test de capturas")
        
        # Configurar Chrome con opciones básicas
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--start-maximized")
        
        # Usar ChromeDriver local
        service = Service("chromedriver.exe")
        
        # Crear driver
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(10)
        driver.maximize_window()
        
        try:
            # Ir a una página simple
            print("🔍 DEBUG: Navegando a página de login")
            driver.get("http://localhost:5000/login")
            time.sleep(3)
            
            # Verificar que la página se cargó
            title = driver.title
            print(f"🔍 DEBUG: Título de la página: {title}")
            
            # Verificar elementos
            try:
                username_field = driver.find_element(By.ID, "username")
                print("🔍 DEBUG: Campo username encontrado")
            except:
                print("❌ DEBUG: Campo username NO encontrado")
            
            # Tomar captura con método directo
            print("🔍 DEBUG: Tomando captura directa...")
            timestamp = datetime.datetime.now().strftime("%H%M%S")
            filename = f"tests/test_login/captures/debug_direct_{timestamp}.png"
            
            # Método 1: save_screenshot directo
            driver.save_screenshot(filename)
            
            if os.path.exists(filename):
                size = os.path.getsize(filename)
                print(f"🔍 DEBUG: Captura guardada: {filename} ({size} bytes)")
                
                if size > 10000:
                    print("✅ DEBUG: Captura parece tener contenido")
                else:
                    print("❌ DEBUG: Captura parece estar vacía")
            else:
                print("❌ DEBUG: No se pudo guardar la captura")
            
            # Método 2: get_screenshot_as_png
            print("🔍 DEBUG: Probando get_screenshot_as_png...")
            screenshot_data = driver.get_screenshot_as_png()
            print(f"🔍 DEBUG: Datos de screenshot: {len(screenshot_data)} bytes")
            
            # Método 3: Verificar viewport
            viewport_size = driver.execute_script("return [window.innerWidth, window.innerHeight];")
            print(f"🔍 DEBUG: Tamaño del viewport: {viewport_size}")
            
            # Método 4: Verificar si hay contenido visible
            body_text = driver.find_element(By.TAG_NAME, "body").text
            print(f"🔍 DEBUG: Texto del body: {body_text[:100]}...")
            
        except Exception as e:
            print(f"❌ DEBUG: Error durante el test: {e}")
        
        finally:
            driver.quit()
            print("🔍 DEBUG: Test de debug completado")
    
    def test_debug_screenshot_with_wait(self):
        """
        Debug con esperas específicas
        """
        print("🔍 DEBUG: Test con esperas específicas")
        
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--start-maximized")
        
        service = Service("chromedriver.exe")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(10)
        driver.maximize_window()
        
        try:
            driver.get("http://localhost:5000/login")
            
            # Esperar específicamente
            print("🔍 DEBUG: Esperando 5 segundos...")
            time.sleep(5)
            
            # Verificar readyState
            ready_state = driver.execute_script("return document.readyState")
            print(f"🔍 DEBUG: ReadyState: {ready_state}")
            
            # Verificar si hay imágenes
            images_count = driver.execute_script("return document.images.length")
            print(f"🔍 DEBUG: Número de imágenes: {images_count}")
            
            # Tomar captura después de esperas
            timestamp = datetime.datetime.now().strftime("%H%M%S")
            filename = f"tests/test_login/captures/debug_with_wait_{timestamp}.png"
            
            driver.save_screenshot(filename)
            
            if os.path.exists(filename):
                size = os.path.getsize(filename)
                print(f"🔍 DEBUG: Captura con espera: {filename} ({size} bytes)")
            else:
                print("❌ DEBUG: No se pudo guardar captura con espera")
                
        except Exception as e:
            print(f"❌ DEBUG: Error en test con espera: {e}")
        
        finally:
            driver.quit() 