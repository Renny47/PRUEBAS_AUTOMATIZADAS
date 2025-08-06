import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime
import ssl

# Configurar SSL para evitar errores de certificado
ssl._create_default_https_context = ssl._create_unverified_context

@pytest.fixture(scope="function")
def driver():
    """
    Fixture para crear y configurar el WebDriver
    """
    # Configurar opciones de Chrome
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--headless")  # Ejecutar en modo headless
    
    # Usar ChromeDriver local
    service = Service("chromedriver.exe")
    
    # Crear driver
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()

@pytest.fixture(scope="function")
def driver_visible():
    """
    Fixture para crear WebDriver visible (sin headless) - MEJORADO PARA GRABACIÓN
    """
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
    driver.implicitly_wait(15)  # Aumentar tiempo de espera implícita
    
    # Maximizar ventana
    driver.maximize_window()
    
    # Configurar script para ocultar indicadores de automatización
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    yield driver
    
    # Pausa antes de cerrar para que se vea en la grabación
    time.sleep(2)
    driver.quit()

@pytest.fixture
def base_url():
    """
    URL base para las pruebas
    """
    return "http://localhost:5000"

@pytest.fixture
def admin_credentials():
    """
    Credenciales del administrador por defecto
    """
    return {
        "username": "admin",
        "password": "admin123"
    }

@pytest.fixture
def test_user_data():
    """
    Datos de prueba para registro de usuario
    """
    return {
        "nombre_completo": "Usuario Prueba",
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123",
        "confirm_password": "testpass123"
    }

@pytest.fixture
def test_client_data():
    """
    Datos de prueba para cliente
    """
    return {
        "nombre": "Cliente Prueba",
        "correo": "cliente@test.com",
        "telefono": "123456789",
        "direccion": "Dirección de Prueba"
    }

@pytest.fixture
def test_provider_data():
    """
    Datos de prueba para proveedor
    """
    return {
        "nombre": "Proveedor Prueba",
        "contacto": "proveedor@test.com",
        "telefono": "987654321",
        "direccion": "Dirección Proveedor"
    }

@pytest.fixture
def screenshot_dir():
    """
    Directorio específico para capturas de editar clientes
    """
    # Crear directorio específico para editar clientes
    editar_clientes_screenshot_dir = "tests/test_editar_clientes/captures"
    os.makedirs(editar_clientes_screenshot_dir, exist_ok=True)
    return editar_clientes_screenshot_dir

@pytest.fixture
def take_screenshot(driver_visible, screenshot_dir, request):
    """
    Fixture MEJORADO para tomar capturas de pantalla durante grabación
    """
    def _take_screenshot(name):
        # Esperar más tiempo para que la página esté completamente cargada
        time.sleep(5)
        
        # Verificar que el documento esté listo
        try:
            ready_state = driver_visible.execute_script("return document.readyState")
            if ready_state != "complete":
                print(f"⚠️ ReadyState no es 'complete': {ready_state}")
                time.sleep(3)
        except:
            pass
        
        # Esperar adicional para que las imágenes se carguen
        try:
            images_loaded = driver_visible.execute_script("return document.images.length")
            print(f"📸 Imágenes en la página: {images_loaded}")
        except:
            pass
        
        timestamp = datetime.datetime.now().strftime("%H%M%S")
        filename = f"{screenshot_dir}/editar_clientes_{request.node.name}_{name}_{timestamp}.png"
        
        # Tomar captura usando driver_visible
        try:
            # Forzar un repaint antes de la captura
            driver_visible.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)
            
            driver_visible.save_screenshot(filename)
            
            # Verificar que la imagen se guardó correctamente
            if os.path.exists(filename):
                size = os.path.getsize(filename)
                if size > 100000:  # Mínimo 100KB para capturas reales
                    print(f"📸 Captura guardada exitosamente: {filename} ({size} bytes)")
                else:
                    print(f"⚠️ Captura posiblemente vacía: {filename} ({size} bytes)")
            else:
                print(f"❌ No se pudo guardar la captura: {filename}")
                
        except Exception as e:
            print(f"❌ Error tomando screenshot: {e}")
        
        # Pausa adicional para que se vea en la grabación
        time.sleep(2)
        
        return filename
    
    return _take_screenshot 