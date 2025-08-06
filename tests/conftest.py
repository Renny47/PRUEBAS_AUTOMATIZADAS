import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import ssl
import datetime

# Configurar SSL para evitar problemas de certificados
ssl._create_default_https_context = ssl._create_unverified_context

@pytest.fixture(scope="function")
def driver():
    """
    Fixture para crear y configurar el driver de Chrome
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Ejecutar en modo headless
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--ignore-ssl-errors")
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--allow-running-insecure-content")
    
    try:
        # Intentar usar webdriver-manager
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
    except Exception as e:
        print(f"Error con webdriver-manager: {e}")
        print("Intentando usar ChromeDriver local...")
        
        # Intentar usar ChromeDriver local si está disponible
        try:
            # Buscar chromedriver en el PATH o en ubicaciones comunes
            chromedriver_paths = [
                "chromedriver.exe",  # En PATH
                "./chromedriver.exe",  # En directorio actual
                "C:/chromedriver.exe",  # En C:/
                os.path.expanduser("~/chromedriver.exe"),  # En home del usuario
            ]
            
            chromedriver_path = None
            for path in chromedriver_paths:
                if os.path.exists(path):
                    chromedriver_path = path
                    break
            
            if chromedriver_path:
                service = Service(chromedriver_path)
                driver = webdriver.Chrome(service=service, options=chrome_options)
            else:
                raise Exception("No se encontró ChromeDriver local")
                
        except Exception as local_error:
            print(f"Error con ChromeDriver local: {local_error}")
            print("Por favor, descarga ChromeDriver manualmente desde:")
            print("https://chromedriver.chromium.org/downloads")
            print("Y colócalo en el directorio del proyecto o en el PATH")
            raise Exception("No se pudo inicializar ChromeDriver")
    
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()

@pytest.fixture(scope="function")
def driver_visible():
    """
    Fixture para crear y configurar el driver de Chrome VISIBLE (sin headless)
    """
    chrome_options = Options()
    # NO usar --headless para que sea visible
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--ignore-ssl-errors")
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--allow-running-insecure-content")
    chrome_options.add_argument("--start-maximized")  # Maximizar ventana
    
    try:
        # Intentar usar webdriver-manager
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
    except Exception as e:
        print(f"Error con webdriver-manager: {e}")
        print("Intentando usar ChromeDriver local...")
        
        # Intentar usar ChromeDriver local si está disponible
        try:
            # Buscar chromedriver en el PATH o en ubicaciones comunes
            chromedriver_paths = [
                "chromedriver.exe",  # En PATH
                "./chromedriver.exe",  # En directorio actual
                "C:/chromedriver.exe",  # En C:/
                os.path.expanduser("~/chromedriver.exe"),  # En home del usuario
            ]
            
            chromedriver_path = None
            for path in chromedriver_paths:
                if os.path.exists(path):
                    chromedriver_path = path
                    break
            
            if chromedriver_path:
                service = Service(chromedriver_path)
                driver = webdriver.Chrome(service=service, options=chrome_options)
            else:
                raise Exception("No se encontró ChromeDriver local")
                
        except Exception as local_error:
            print(f"Error con ChromeDriver local: {local_error}")
            print("Por favor, descarga ChromeDriver manualmente desde:")
            print("https://chromedriver.chromium.org/downloads")
            print("Y colócalo en el directorio del proyecto o en el PATH")
            raise Exception("No se pudo inicializar ChromeDriver")
    
    driver.implicitly_wait(10)
    
    yield driver
    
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
    Directorio para guardar capturas de pantalla
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_dir = f"test_screenshots_{timestamp}"
    os.makedirs(screenshot_dir, exist_ok=True)
    return screenshot_dir

@pytest.fixture
def take_screenshot(driver, screenshot_dir, request):
    """
    Fixture para tomar capturas de pantalla mejorado
    """
    def _take_screenshot(name):
        # Esperar a que la página esté completamente cargada
        time.sleep(2)
        
        # Esperar a que el documento esté listo
        try:
            WebDriverWait(driver, 10).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        except:
            pass  # Si no se puede verificar, continuar
        
        # Esperar un poco más para asegurar que todo esté renderizado
        time.sleep(1)
        
        timestamp = datetime.datetime.now().strftime("%H%M%S")
        filename = f"{screenshot_dir}/{request.node.name}_{name}_{timestamp}.png"
        driver.save_screenshot(filename)
        
        # Verificar que la imagen se guardó correctamente
        if os.path.exists(filename) and os.path.getsize(filename) > 1000:
            print(f"📸 Captura guardada: {filename}")
        else:
            print(f"⚠️ Captura posiblemente vacía: {filename}")
        
        return filename
    
    return _take_screenshot 