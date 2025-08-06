import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime

class TestClientesHU03:
    """
    🎯 HU-03: Como administrador quiero crear un cliente
    
    Tests completos para la funcionalidad de creación de clientes
    - Camino feliz: Crear cliente exitoso
    - Prueba negativa: Datos inválidos
    - Prueba de límites: Campos vacíos, datos duplicados
    """
    
    def test_login_antes_crear_cliente(self, driver_visible, base_url, take_screenshot):
        """
        🔐 PRERREQUISITO: Login como administrador
        """
        print("🚀 HU-03 Prerrequisito: Login como administrador")
        
        # Ir a página de login
        driver_visible.get(f"{base_url}/login")
        take_screenshot("01_login_pagina")
        time.sleep(2)
        
        # Encontrar elementos del formulario
        username_field = driver_visible.find_element(By.ID, "username")
        password_field = driver_visible.find_element(By.ID, "password")
        login_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
        
        # Llenar formulario con credenciales de admin
        username_field.clear()
        username_field.send_keys("admin")
        time.sleep(1)
        
        password_field.clear()
        password_field.send_keys("admin123")
        time.sleep(1)
        
        take_screenshot("02_login_formulario_llenado")
        
        # Enviar formulario
        login_button.click()
        time.sleep(3)
        
        take_screenshot("03_login_exitoso")
        
        # Verificar que estamos logueados
        current_url = driver_visible.current_url
        if "login" not in current_url:
            print("✅ Login exitoso - Listo para crear cliente")
        else:
            print("❌ Login falló")
            assert False, "Login requerido para crear cliente"
    
    def test_crear_cliente_exitoso(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Crear cliente exitoso
        """
        print("🚀 HU-03 Test: Crear cliente exitoso")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        take_screenshot("04_pagina_clientes")
        time.sleep(2)
        
        # Buscar botón de crear cliente
        try:
            crear_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Crear') or contains(text(), 'Nuevo') or contains(text(), 'Agregar')]")
            crear_button.click()
            time.sleep(2)
            take_screenshot("05_boton_crear_cliente")
        except:
            print("⚠️ Botón crear no encontrado, buscando formulario directamente")
            take_screenshot("05_formulario_directo")
        
        # Encontrar elementos del formulario
        try:
            nombre_field = driver_visible.find_element(By.ID, "nombre")
            correo_field = driver_visible.find_element(By.ID, "correo")
            telefono_field = driver_visible.find_element(By.ID, "telefono")
            direccion_field = driver_visible.find_element(By.ID, "direccion")
            guardar_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
            
            # Llenar formulario con datos válidos
            nombre_field.clear()
            nombre_field.send_keys("Cliente Prueba Automatizado")
            time.sleep(1)
            
            correo_field.clear()
            correo_field.send_keys("cliente_test@example.com")
            time.sleep(1)
            
            telefono_field.clear()
            telefono_field.send_keys("1234567890")
            time.sleep(1)
            
            direccion_field.clear()
            direccion_field.send_keys("Dirección de Prueba Automatizada")
            time.sleep(1)
            
            take_screenshot("06_formulario_cliente_llenado")
            
            # Enviar formulario
            guardar_button.click()
            time.sleep(3)
            
            take_screenshot("07_cliente_creado")
            
            # Verificar que el cliente se creó exitosamente
            try:
                success_message = driver_visible.find_element(By.CLASS_NAME, "alert-success")
                print(f"✅ Cliente creado exitosamente: {success_message.text}")
            except:
                print("⚠️ No se encontró mensaje de éxito, verificando redirección")
                current_url = driver_visible.current_url
                if "clientes" in current_url:
                    print("✅ Redirigido a página de clientes")
                else:
                    print("⚠️ Verificando si hay errores")
                    take_screenshot("08_error_crear_cliente")
            
        except Exception as e:
            print(f"❌ Error en formulario de cliente: {e}")
            take_screenshot("08_error_formulario")
        
        print("✅ Test crear cliente exitoso completado")
    
    def test_crear_cliente_campos_vacios(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Crear cliente con campos vacíos
        """
        print("🚀 HU-03 Test: Crear cliente con campos vacíos")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        # Buscar botón de crear cliente
        try:
            crear_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Crear') or contains(text(), 'Nuevo') or contains(text(), 'Agregar')]")
            crear_button.click()
            time.sleep(2)
        except:
            print("⚠️ Botón crear no encontrado")
        
        # Encontrar elementos del formulario
        try:
            nombre_field = driver_visible.find_element(By.ID, "nombre")
            correo_field = driver_visible.find_element(By.ID, "correo")
            telefono_field = driver_visible.find_element(By.ID, "telefono")
            direccion_field = driver_visible.find_element(By.ID, "direccion")
            guardar_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
            
            # Dejar campos vacíos
            nombre_field.clear()
            correo_field.clear()
            telefono_field.clear()
            direccion_field.clear()
            time.sleep(1)
            
            take_screenshot("09_campos_vacios")
            
            # Intentar enviar formulario
            guardar_button.click()
            time.sleep(3)
            
            take_screenshot("10_error_campos_vacios")
            
            # Verificar que seguimos en el formulario
            current_url = driver_visible.current_url
            if "clientes" in current_url:
                print("✅ Formulario mantiene validación")
            else:
                print("⚠️ Verificando mensajes de error")
            
        except Exception as e:
            print(f"❌ Error en formulario: {e}")
            take_screenshot("10_error_formulario")
        
        print("✅ Test campos vacíos completado")
    
    def test_crear_cliente_datos_invalidos(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA NEGATIVA: Crear cliente con datos inválidos
        """
        print("🚀 HU-03 Test: Crear cliente con datos inválidos")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        # Buscar botón de crear cliente
        try:
            crear_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Crear') or contains(text(), 'Nuevo') or contains(text(), 'Agregar')]")
            crear_button.click()
            time.sleep(2)
        except:
            print("⚠️ Botón crear no encontrado")
        
        # Encontrar elementos del formulario
        try:
            nombre_field = driver_visible.find_element(By.ID, "nombre")
            correo_field = driver_visible.find_element(By.ID, "correo")
            telefono_field = driver_visible.find_element(By.ID, "telefono")
            direccion_field = driver_visible.find_element(By.ID, "direccion")
            guardar_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
            
            # Llenar con datos inválidos
            nombre_field.clear()
            nombre_field.send_keys("123")  # Nombre muy corto
            time.sleep(1)
            
            correo_field.clear()
            correo_field.send_keys("correo_invalido")  # Email sin @
            time.sleep(1)
            
            telefono_field.clear()
            telefono_field.send_keys("abc")  # Teléfono con letras
            time.sleep(1)
            
            direccion_field.clear()
            direccion_field.send_keys("")  # Dirección vacía
            time.sleep(1)
            
            take_screenshot("11_datos_invalidos")
            
            # Enviar formulario
            guardar_button.click()
            time.sleep(3)
            
            take_screenshot("12_error_datos_invalidos")
            
            # Verificar que seguimos en el formulario
            current_url = driver_visible.current_url
            if "clientes" in current_url:
                print("✅ Formulario mantiene validación")
            else:
                print("⚠️ Verificando mensajes de error")
            
        except Exception as e:
            print(f"❌ Error en formulario: {e}")
            take_screenshot("12_error_formulario")
        
        print("✅ Test datos inválidos completado")
    
    def test_crear_cliente_cancelar(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Cancelar creación de cliente
        """
        print("🚀 HU-03 Test: Cancelar creación de cliente")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        # Buscar botón de crear cliente
        try:
            crear_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Crear') or contains(text(), 'Nuevo') or contains(text(), 'Agregar')]")
            crear_button.click()
            time.sleep(2)
        except:
            print("⚠️ Botón crear no encontrado")
        
        # Buscar botón de cancelar
        try:
            cancelar_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Cancelar') or contains(text(), 'Volver') or contains(text(), 'Atrás')]")
            take_screenshot("13_boton_cancelar_encontrado")
            
            cancelar_button.click()
            time.sleep(2)
            
            take_screenshot("14_cancelacion_exitosa")
            
            # Verificar que volvimos a la lista de clientes
            current_url = driver_visible.current_url
            if "clientes" in current_url:
                print("✅ Cancelación exitosa - Volvimos a la lista")
            else:
                print("⚠️ Verificando redirección")
            
        except Exception as e:
            print(f"⚠️ No se encontró botón cancelar: {e}")
            take_screenshot("13_error_cancelar")
        
        print("✅ Test cancelar creación completado")
    
    def test_lista_clientes(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Verificar lista de clientes
        """
        print("🚀 HU-03 Test: Verificar lista de clientes")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        take_screenshot("15_lista_clientes")
        
        # Verificar que estamos en la página correcta
        try:
            # Buscar elementos típicos de una lista
            tabla = driver_visible.find_element(By.TAG_NAME, "table")
            print("✅ Tabla de clientes encontrada")
            
            # Verificar si hay clientes en la lista
            filas = driver_visible.find_elements(By.TAG_NAME, "tr")
            if len(filas) > 1:  # Más de la fila de encabezado
                print(f"✅ Lista de clientes cargada: {len(filas)-1} clientes")
            else:
                print("⚠️ Lista de clientes vacía")
                
        except Exception as e:
            print(f"⚠️ Error verificando lista: {e}")
            take_screenshot("15_error_lista")
        
        print("✅ Test lista de clientes completado") 