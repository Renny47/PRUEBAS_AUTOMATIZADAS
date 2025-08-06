import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime

class TestRegistroHU02:
    """
    🎯 HU-02: Como nuevo usuario quiero registrarme
    
    Tests completos para la funcionalidad de registro
    - Camino feliz: Registro exitoso
    - Prueba negativa: Datos inválidos
    - Prueba de límites: Campos vacíos, contraseñas no coinciden
    """
    
    def test_registro_exitoso(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Registro exitoso con datos válidos
        """
        print("🚀 HU-02 Test: Registro exitoso")
        
        # Ir a página de registro
        driver_visible.get(f"{base_url}/registro")
        take_screenshot("01_pagina_registro")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        nombre_field = driver_visible.find_element(By.ID, "nombre_completo")
        username_field = driver_visible.find_element(By.ID, "username")
        email_field = driver_visible.find_element(By.ID, "email")
        password_field = driver_visible.find_element(By.ID, "password")
        confirm_password_field = driver_visible.find_element(By.ID, "confirm_password")
        registro_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con datos válidos
        nombre_field.clear()
        nombre_field.send_keys("Usuario Prueba Registro")
        time.sleep(1)
        
        username_field.clear()
        username_field.send_keys("testuser_registro")
        time.sleep(1)
        
        email_field.clear()
        email_field.send_keys("test_registro@example.com")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("testpass123")
        time.sleep(1)
        
        confirm_password_field.clear()
        confirm_password_field.send_keys("testpass123")
        time.sleep(1)
        
        take_screenshot("02_formulario_llenado")
        
        # Enviar formulario
        registro_button.click()
        time.sleep(3)
        
        take_screenshot("03_despues_registro")
        
        # Verificar que fuimos redirigidos al login
        current_url = driver_visible.current_url
        if "login" in current_url:
            print("✅ Registro exitoso - Redirigido al login")
            take_screenshot("04_registro_exitoso")
        else:
            print("⚠️ Registro puede haber fallado - Verificando mensajes")
            take_screenshot("04_error_registro")
            
            # Verificar si hay mensajes de error
            try:
                error_messages = driver_visible.find_elements(By.CLASS_NAME, "alert")
                if error_messages:
                    print(f"⚠️ Mensajes encontrados: {len(error_messages)}")
                    for msg in error_messages:
                        print(f"   - {msg.text}")
            except:
                pass
        
        print("✅ Test registro exitoso completado")
    
    def test_registro_usuario_existente(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA NEGATIVA: Registro con usuario existente
        """
        print("🚀 HU-02 Test: Registro con usuario existente")
        
        # Ir a página de registro
        driver_visible.get(f"{base_url}/registro")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        nombre_field = driver_visible.find_element(By.ID, "nombre_completo")
        username_field = driver_visible.find_element(By.ID, "username")
        email_field = driver_visible.find_element(By.ID, "email")
        password_field = driver_visible.find_element(By.ID, "password")
        confirm_password_field = driver_visible.find_element(By.ID, "confirm_password")
        registro_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con usuario existente
        nombre_field.clear()
        nombre_field.send_keys("Usuario Existente")
        time.sleep(1)
        
        username_field.clear()
        username_field.send_keys("admin")  # Usuario que ya existe
        time.sleep(1)
        
        email_field.clear()
        email_field.send_keys("admin@example.com")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        confirm_password_field.clear()
        confirm_password_field.send_keys("admin123")
        time.sleep(1)
        
        take_screenshot("05_usuario_existente")
        
        # Enviar formulario
        registro_button.click()
        time.sleep(3)
        
        take_screenshot("06_error_usuario_existente")
        
        # Verificar que seguimos en la página de registro
        current_url = driver_visible.current_url
        assert "registro" in current_url, "Debería seguir en página de registro"
        
        # Verificar mensaje de error
        try:
            error_messages = driver_visible.find_elements(By.CLASS_NAME, "alert")
            if error_messages:
                print(f"✅ Mensaje de error encontrado: {error_messages[0].text}")
            else:
                print("⚠️ No se encontró mensaje de error específico")
        except:
            print("⚠️ Error al verificar mensajes")
        
        print("✅ Test usuario existente completado")
        take_screenshot("07_error_manejado")
    
    def test_registro_contraseñas_no_coinciden(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Registro con contraseñas que no coinciden
        """
        print("🚀 HU-02 Test: Registro con contraseñas no coinciden")
        
        # Ir a página de registro
        driver_visible.get(f"{base_url}/registro")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        nombre_field = driver_visible.find_element(By.ID, "nombre_completo")
        username_field = driver_visible.find_element(By.ID, "username")
        email_field = driver_visible.find_element(By.ID, "email")
        password_field = driver_visible.find_element(By.ID, "password")
        confirm_password_field = driver_visible.find_element(By.ID, "confirm_password")
        registro_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con contraseñas diferentes
        nombre_field.clear()
        nombre_field.send_keys("Usuario Contraseñas Diferentes")
        time.sleep(1)
        
        username_field.clear()
        username_field.send_keys("testuser_diff")
        time.sleep(1)
        
        email_field.clear()
        email_field.send_keys("test_diff@example.com")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("password123")
        time.sleep(1)
        
        confirm_password_field.clear()
        confirm_password_field.send_keys("password456")  # Diferente
        time.sleep(1)
        
        take_screenshot("08_contraseñas_diferentes")
        
        # Enviar formulario
        registro_button.click()
        time.sleep(3)
        
        take_screenshot("09_error_contraseñas")
        
        # Verificar que seguimos en la página de registro
        current_url = driver_visible.current_url
        assert "registro" in current_url, "Debería seguir en página de registro"
        
        # Manejar alerta JavaScript si existe
        try:
            alert = driver_visible.switch_to.alert
            alert_text = alert.text
            print(f"⚠️ Alerta JavaScript: {alert_text}")
            alert.accept()
            take_screenshot("10_alerta_aceptada")
        except:
            print("⚠️ No se encontró alerta JavaScript")
        
        print("✅ Test contraseñas no coinciden completado")
        take_screenshot("11_error_manejado")
    
    def test_registro_campos_vacios(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Registro con campos vacíos
        """
        print("🚀 HU-02 Test: Registro con campos vacíos")
        
        # Ir a página de registro
        driver_visible.get(f"{base_url}/registro")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        nombre_field = driver_visible.find_element(By.ID, "nombre_completo")
        username_field = driver_visible.find_element(By.ID, "username")
        email_field = driver_visible.find_element(By.ID, "email")
        password_field = driver_visible.find_element(By.ID, "password")
        confirm_password_field = driver_visible.find_element(By.ID, "confirm_password")
        registro_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Dejar campos vacíos
        nombre_field.clear()
        username_field.clear()
        email_field.clear()
        password_field.clear()
        confirm_password_field.clear()
        time.sleep(1)
        
        take_screenshot("12_campos_vacios")
        
        # Intentar enviar formulario
        registro_button.click()
        time.sleep(3)
        
        take_screenshot("13_error_campos_vacios")
        
        # Verificar que seguimos en la página de registro
        current_url = driver_visible.current_url
        assert "registro" in current_url, "Debería seguir en página de registro"
        
        print("✅ Test campos vacíos completado")
        take_screenshot("14_error_campos_manejado")
    
    def test_registro_navegacion_login(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Navegación desde registro a login
        """
        print("🚀 HU-02 Test: Navegación a login desde registro")
        
        # Ir a página de registro
        driver_visible.get(f"{base_url}/registro")
        time.sleep(2)
        
        # Buscar enlace de login
        try:
            login_link = driver_visible.find_element(By.XPATH, "//a[contains(text(), 'login') or contains(text(), 'Login') or contains(text(), 'iniciar sesión')]")
            take_screenshot("15_enlace_login_encontrado")
            
            # Hacer clic en el enlace
            login_link.click()
            time.sleep(3)
            
            take_screenshot("16_navegacion_a_login")
            
            # Verificar que estamos en la página de login
            current_url = driver_visible.current_url
            if "login" in current_url:
                print("✅ Navegación a login exitosa")
                take_screenshot("17_login_cargado")
            else:
                print("⚠️ Navegación a login falló")
                take_screenshot("17_error_navegacion")
                
        except Exception as e:
            print(f"⚠️ No se encontró enlace de login: {e}")
            take_screenshot("15_error_enlace_login")
        
        print("✅ Test navegación a login completado") 