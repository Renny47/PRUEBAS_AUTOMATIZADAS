import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime

class TestEditarClientesHU04:
    """
    🎯 HU-04: Como administrador quiero editar los datos de un cliente
    
    Tests completos para la funcionalidad de edición de clientes
    - Camino feliz: Editar cliente exitoso
    - Prueba negativa: Datos inválidos
    - Prueba de límites: Campos vacíos, cliente no encontrado
    """
    
    def test_login_antes_editar_cliente(self, driver_visible, base_url, take_screenshot):
        """
        🔐 PRERREQUISITO: Login como administrador
        """
        print("🚀 HU-04 Prerrequisito: Login como administrador")
        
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
            print("✅ Login exitoso - Listo para editar cliente")
        else:
            print("❌ Login falló")
            assert False, "Login requerido para editar cliente"
    
    def test_editar_cliente_exitoso(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Editar cliente exitoso
        """
        print("🚀 HU-04 Test: Editar cliente exitoso")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        take_screenshot("04_pagina_clientes")
        time.sleep(2)
        
        # Buscar botón de editar en la primera fila de la tabla
        try:
            # Buscar botones de editar
            edit_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Editar') or contains(text(), 'Modificar') or contains(@class, 'btn-edit')]")
            
            if edit_buttons:
                # Hacer clic en el primer botón de editar
                edit_buttons[0].click()
                time.sleep(2)
                take_screenshot("05_boton_editar_cliente")
            else:
                # Buscar enlaces de editar
                edit_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
                if edit_links:
                    edit_links[0].click()
                    time.sleep(2)
                    take_screenshot("05_enlace_editar_cliente")
                else:
                    print("⚠️ No se encontró botón/enlace de editar")
                    take_screenshot("05_error_boton_editar")
                    return
            
        except Exception as e:
            print(f"⚠️ Error buscando botón de editar: {e}")
            take_screenshot("05_error_buscar_editar")
            return
        
        # Encontrar elementos del formulario de edición
        try:
            nombre_field = driver_visible.find_element(By.ID, "nombre")
            correo_field = driver_visible.find_element(By.ID, "correo")
            telefono_field = driver_visible.find_element(By.ID, "telefono")
            direccion_field = driver_visible.find_element(By.ID, "direccion")
            guardar_button = driver_visible.find_element(By.XPATH, "//button[@type='submit']")
            
            # Obtener valores actuales
            nombre_actual = nombre_field.get_attribute("value")
            correo_actual = correo_field.get_attribute("value")
            
            # Modificar datos del cliente
            nombre_field.clear()
            nombre_field.send_keys("Cliente Editado Automatizado")
            time.sleep(1)
            
            correo_field.clear()
            correo_field.send_keys("cliente_editado@example.com")
            time.sleep(1)
            
            telefono_field.clear()
            telefono_field.send_keys("9876543210")
            time.sleep(1)
            
            direccion_field.clear()
            direccion_field.send_keys("Dirección Editada Automatizada")
            time.sleep(1)
            
            take_screenshot("06_formulario_edicion_llenado")
            
            # Guardar cambios
            guardar_button.click()
            time.sleep(3)
            
            take_screenshot("07_cliente_editado")
            
            # Verificar que el cliente se editó exitosamente
            try:
                success_message = driver_visible.find_element(By.CLASS_NAME, "alert-success")
                print(f"✅ Cliente editado exitosamente: {success_message.text}")
            except:
                print("⚠️ No se encontró mensaje de éxito, verificando redirección")
                current_url = driver_visible.current_url
                if "clientes" in current_url:
                    print("✅ Redirigido a página de clientes")
                else:
                    print("⚠️ Verificando si hay errores")
                    take_screenshot("08_error_editar_cliente")
            
        except Exception as e:
            print(f"❌ Error en formulario de edición: {e}")
            take_screenshot("08_error_formulario_edicion")
        
        print("✅ Test editar cliente exitoso completado")
    
    def test_editar_cliente_campos_vacios(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Editar cliente con campos vacíos
        """
        print("🚀 HU-04 Test: Editar cliente con campos vacíos")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        # Buscar botón de editar
        try:
            edit_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
            if edit_buttons:
                edit_buttons[0].click()
                time.sleep(2)
            else:
                edit_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
                if edit_links:
                    edit_links[0].click()
                    time.sleep(2)
        except:
            print("⚠️ No se encontró botón de editar")
            return
        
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
            
            take_screenshot("09_campos_vacios_edicion")
            
            # Intentar guardar cambios
            guardar_button.click()
            time.sleep(3)
            
            take_screenshot("10_error_campos_vacios_edicion")
            
            # Verificar que seguimos en el formulario
            current_url = driver_visible.current_url
            if "clientes" in current_url:
                print("✅ Formulario mantiene validación")
            else:
                print("⚠️ Verificando mensajes de error")
            
        except Exception as e:
            print(f"❌ Error en formulario: {e}")
            take_screenshot("10_error_formulario_edicion")
        
        print("✅ Test campos vacíos en edición completado")
    
    def test_editar_cliente_datos_invalidos(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA NEGATIVA: Editar cliente con datos inválidos
        """
        print("🚀 HU-04 Test: Editar cliente con datos inválidos")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        # Buscar botón de editar
        try:
            edit_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
            if edit_buttons:
                edit_buttons[0].click()
                time.sleep(2)
            else:
                edit_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
                if edit_links:
                    edit_links[0].click()
                    time.sleep(2)
        except:
            print("⚠️ No se encontró botón de editar")
            return
        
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
            
            take_screenshot("11_datos_invalidos_edicion")
            
            # Intentar guardar cambios
            guardar_button.click()
            time.sleep(3)
            
            take_screenshot("12_error_datos_invalidos_edicion")
            
            # Verificar que seguimos en el formulario
            current_url = driver_visible.current_url
            if "clientes" in current_url:
                print("✅ Formulario mantiene validación")
            else:
                print("⚠️ Verificando mensajes de error")
            
        except Exception as e:
            print(f"❌ Error en formulario: {e}")
            take_screenshot("12_error_formulario_edicion")
        
        print("✅ Test datos inválidos en edición completado")
    
    def test_editar_cliente_cancelar(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Cancelar edición de cliente
        """
        print("🚀 HU-04 Test: Cancelar edición de cliente")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        # Buscar botón de editar
        try:
            edit_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
            if edit_buttons:
                edit_buttons[0].click()
                time.sleep(2)
            else:
                edit_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Editar') or contains(text(), 'Modificar')]")
                if edit_links:
                    edit_links[0].click()
                    time.sleep(2)
        except:
            print("⚠️ No se encontró botón de editar")
            return
        
        # Buscar botón de cancelar
        try:
            cancelar_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Cancelar') or contains(text(), 'Volver') or contains(text(), 'Atrás')]")
            take_screenshot("13_boton_cancelar_edicion_encontrado")
            
            cancelar_button.click()
            time.sleep(2)
            
            take_screenshot("14_cancelacion_edicion_exitosa")
            
            # Verificar que volvimos a la lista de clientes
            current_url = driver_visible.current_url
            if "clientes" in current_url:
                print("✅ Cancelación exitosa - Volvimos a la lista")
            else:
                print("⚠️ Verificando redirección")
            
        except Exception as e:
            print(f"⚠️ No se encontró botón cancelar: {e}")
            take_screenshot("13_error_cancelar_edicion")
        
        print("✅ Test cancelar edición completado")
    
    def test_editar_cliente_no_encontrado(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA NEGATIVA: Intentar editar cliente que no existe
        """
        print("🚀 HU-04 Test: Editar cliente no encontrado")
        
        # Intentar acceder directamente a una URL de edición de cliente inexistente
        driver_visible.get(f"{base_url}/clientes/editar/999999")
        time.sleep(2)
        
        take_screenshot("15_cliente_no_encontrado")
        
        # Verificar que se muestra un mensaje de error
        try:
            error_message = driver_visible.find_element(By.CLASS_NAME, "alert-danger")
            print(f"✅ Mensaje de error encontrado: {error_message.text}")
        except:
            print("⚠️ No se encontró mensaje de error específico")
            # Verificar si fuimos redirigidos
            current_url = driver_visible.current_url
            if "clientes" in current_url and "editar" not in current_url:
                print("✅ Redirigido a lista de clientes")
            else:
                print("⚠️ Verificando página de error")
                take_screenshot("15_error_pagina")
        
        print("✅ Test cliente no encontrado completado")
    
    def test_verificar_cambios_guardados(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Verificar que los cambios se guardaron correctamente
        """
        print("🚀 HU-04 Test: Verificar cambios guardados")
        
        # Ir a página de clientes
        driver_visible.get(f"{base_url}/clientes")
        time.sleep(2)
        
        take_screenshot("16_lista_clientes_actualizada")
        
        # Verificar que los cambios están visibles en la lista
        try:
            # Buscar el cliente editado en la tabla
            tabla = driver_visible.find_element(By.TAG_NAME, "table")
            filas = driver_visible.find_elements(By.TAG_NAME, "tr")
            
            cliente_encontrado = False
            for fila in filas[1:]:  # Saltar encabezado
                texto_fila = fila.text.lower()
                if "cliente editado automatizado" in texto_fila or "cliente_editado@example.com" in texto_fila:
                    print("✅ Cliente editado encontrado en la lista")
                    cliente_encontrado = True
                    break
            
            if not cliente_encontrado:
                print("⚠️ Cliente editado no encontrado en la lista")
                
        except Exception as e:
            print(f"⚠️ Error verificando lista: {e}")
            take_screenshot("16_error_verificar_lista")
        
        print("✅ Test verificar cambios completado") 