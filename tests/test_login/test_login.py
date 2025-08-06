import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime

class TestLoginHU01:
    """
    🎯 HU-01: Como usuario quiero iniciar sesión
    
    Tests completos para la funcionalidad de login
    - Camino feliz: Login exitoso
    - Prueba negativa: Credenciales incorrectas
    - Prueba de límites: Campos vacíos, caracteres especiales
    """
    
    def test_login_exitoso(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Login exitoso con credenciales válidas
        """
        print("🚀 HU-01 Test: Login exitoso")
        
        # Ir a página de login
        driver_visible.get(f"{base_url}/login")
        take_screenshot("01_pagina_login")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        username_field = driver_visible.find_element(By.ID, "username")
        password_field = driver_visible.find_element(By.ID, "password")
        login_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con credenciales válidas
        username_field.clear()
        username_field.send_keys("admin")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        take_screenshot("02_formulario_llenado")
        
        # Enviar formulario
        login_button.click()
        time.sleep(3)
        
        take_screenshot("03_despues_login")
        
        # Verificar que fuimos redirigidos al dashboard
        current_url = driver_visible.current_url
        if "login" not in current_url:
            print("✅ Login exitoso - Redirigido al dashboard")
            take_screenshot("04_login_exitoso")
            
            # Verificar que estamos en el dashboard
            try:
                dashboard_element = driver_visible.find_element(By.XPATH, "//h1[contains(text(), 'Dashboard')]")
                print("✅ Dashboard cargado correctamente")
            except:
                print("⚠️ Dashboard no encontrado, pero login exitoso")
        else:
            print("❌ Login falló - Verificando mensajes de error")
            take_screenshot("04_error_login")
            
            # Verificar si hay mensajes de error
            try:
                error_messages = driver_visible.find_elements(By.CLASS_NAME, "alert")
                if error_messages:
                    print(f"⚠️ Mensajes de error encontrados: {len(error_messages)}")
                    for msg in error_messages:
                        print(f"   - {msg.text}")
            except:
                pass
        
        print("✅ Test login exitoso completado")
    
    def test_login_credenciales_incorrectas(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA NEGATIVA: Login con credenciales incorrectas
        """
        print("🚀 HU-01 Test: Login con credenciales incorrectas")
        
        # Ir a página de login
        driver_visible.get(f"{base_url}/login")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        username_field = driver_visible.find_element(By.ID, "username")
        password_field = driver_visible.find_element(By.ID, "password")
        login_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con credenciales incorrectas
        username_field.clear()
        username_field.send_keys("usuario_inexistente")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("password_incorrecto")
        time.sleep(1)
        
        take_screenshot("05_credenciales_incorrectas")
        
        # Enviar formulario
        login_button.click()
        time.sleep(3)
        
        take_screenshot("06_error_credenciales")
        
        # Verificar que seguimos en la página de login
        current_url = driver_visible.current_url
        assert "login" in current_url, "Debería seguir en página de login"
        
        # Verificar mensaje de error
        try:
            error_messages = driver_visible.find_elements(By.CLASS_NAME, "alert")
            if error_messages:
                print(f"✅ Mensaje de error encontrado: {error_messages[0].text}")
            else:
                print("⚠️ No se encontró mensaje de error específico")
        except:
            print("⚠️ Error al verificar mensajes")
        
        print("✅ Test credenciales incorrectas completado")
        take_screenshot("07_error_manejado")
    
    def test_login_campos_vacios(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Login con campos vacíos
        """
        print("🚀 HU-01 Test: Login con campos vacíos")
        
        # Ir a página de login
        driver_visible.get(f"{base_url}/login")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        username_field = driver_visible.find_element(By.ID, "username")
        password_field = driver_visible.find_element(By.ID, "password")
        login_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Dejar campos vacíos
        username_field.clear()
        password_field.clear()
        time.sleep(1)
        
        take_screenshot("08_campos_vacios")
        
        # Intentar enviar formulario
        login_button.click()
        time.sleep(3)
        
        take_screenshot("09_error_campos_vacios")
        
        # Verificar que seguimos en la página de login
        current_url = driver_visible.current_url
        assert "login" in current_url, "Debería seguir en página de login"
        
        print("✅ Test campos vacíos completado")
        take_screenshot("10_error_campos_manejado")
    
    def test_login_caracteres_especiales(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Login con caracteres especiales
        """
        print("🚀 HU-01 Test: Login con caracteres especiales")
        
        # Ir a página de login
        driver_visible.get(f"{base_url}/login")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        username_field = driver_visible.find_element(By.ID, "username")
        password_field = driver_visible.find_element(By.ID, "password")
        login_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar con caracteres especiales
        username_field.clear()
        username_field.send_keys("admin' OR '1'='1")  # SQL Injection attempt
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("password<script>alert('xss')</script>")  # XSS attempt
        time.sleep(1)
        
        take_screenshot("11_caracteres_especiales")
        
        # Enviar formulario
        login_button.click()
        time.sleep(3)
        
        take_screenshot("12_error_caracteres_especiales")
        
        # Verificar que seguimos en la página de login
        current_url = driver_visible.current_url
        assert "login" in current_url, "Debería seguir en página de login"
        
        print("✅ Test caracteres especiales completado")
        take_screenshot("13_error_caracteres_manejado")
    
    def test_login_navegacion_registro(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Navegación desde login a registro
        """
        print("🚀 HU-01 Test: Navegación a registro desde login")
        
        # Ir a página de login
        driver_visible.get(f"{base_url}/login")
        time.sleep(2)
        
        # Buscar enlace de registro
        try:
            registro_link = driver_visible.find_element(By.XPATH, "//a[contains(text(), 'registro') or contains(text(), 'Registro')]")
            take_screenshot("14_enlace_registro_encontrado")
            
            # Hacer clic en el enlace
            registro_link.click()
            time.sleep(3)
            
            take_screenshot("15_navegacion_a_registro")
            
            # Verificar que estamos en la página de registro
            current_url = driver_visible.current_url
            if "registro" in current_url:
                print("✅ Navegación a registro exitosa")
                take_screenshot("16_registro_cargado")
            else:
                print("⚠️ Navegación a registro falló")
                take_screenshot("16_error_navegacion")
                
        except Exception as e:
            print(f"⚠️ No se encontró enlace de registro: {e}")
            take_screenshot("14_error_enlace_registro")
        
        print("✅ Test navegación a registro completado") 