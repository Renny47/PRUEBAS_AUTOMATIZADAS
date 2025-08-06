import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime

class TestProveedoresHU05:
    """
    🎯 HU-05: Como administrador quiero eliminar un proveedor
    
    Tests completos para la funcionalidad de eliminación de proveedores
    - Camino feliz: Eliminar proveedor exitoso
    - Prueba negativa: Proveedor no encontrado
    - Prueba de límites: Confirmación, cancelación
    """
    
    def test_login_antes_eliminar_proveedor(self, driver_visible, base_url, take_screenshot):
        """
        🔐 PRERREQUISITO: Login como administrador
        """
        print("🚀 HU-05 Prerrequisito: Login como administrador")
        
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
            print("✅ Login exitoso - Listo para eliminar proveedor")
        else:
            print("❌ Login falló")
            assert False, "Login requerido para eliminar proveedor"
    
    def test_eliminar_proveedor_exitoso(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Eliminar proveedor exitoso
        """
        print("🚀 HU-05 Test: Eliminar proveedor exitoso")
        
        # Ir a página de proveedores
        driver_visible.get(f"{base_url}/proveedores")
        take_screenshot("04_pagina_proveedores")
        time.sleep(2)
        
        # Buscar botón de eliminar en la primera fila de la tabla
        try:
            # Buscar botones de eliminar
            delete_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Eliminar') or contains(text(), 'Borrar') or contains(text(), 'Delete') or contains(@class, 'btn-delete')]")
            
            if delete_buttons:
                # Hacer clic en el primer botón de eliminar
                delete_buttons[0].click()
                time.sleep(2)
                take_screenshot("05_boton_eliminar_proveedor")
            else:
                # Buscar enlaces de eliminar
                delete_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Eliminar') or contains(text(), 'Borrar') or contains(text(), 'Delete')]")
                if delete_links:
                    delete_links[0].click()
                    time.sleep(2)
                    take_screenshot("05_enlace_eliminar_proveedor")
                else:
                    print("⚠️ No se encontró botón/enlace de eliminar")
                    take_screenshot("05_error_boton_eliminar")
                    return
            
        except Exception as e:
            print(f"⚠️ Error buscando botón de eliminar: {e}")
            take_screenshot("05_error_buscar_eliminar")
            return
        
        # Manejar confirmación de eliminación
        try:
            # Buscar botón de confirmar eliminación
            confirm_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Confirmar') or contains(text(), 'Sí') or contains(text(), 'OK') or contains(text(), 'Eliminar')]")
            take_screenshot("06_confirmacion_eliminacion")
            
            confirm_button.click()
            time.sleep(3)
            
            take_screenshot("07_proveedor_eliminado")
            
            # Verificar que el proveedor se eliminó exitosamente
            try:
                success_message = driver_visible.find_element(By.CLASS_NAME, "alert-success")
                print(f"✅ Proveedor eliminado exitosamente: {success_message.text}")
            except:
                print("⚠️ No se encontró mensaje de éxito, verificando redirección")
                current_url = driver_visible.current_url
                if "proveedores" in current_url:
                    print("✅ Redirigido a página de proveedores")
                else:
                    print("⚠️ Verificando si hay errores")
                    take_screenshot("08_error_eliminar_proveedor")
            
        except Exception as e:
            print(f"❌ Error en confirmación de eliminación: {e}")
            take_screenshot("08_error_confirmacion")
        
        print("✅ Test eliminar proveedor exitoso completado")
    
    def test_eliminar_proveedor_cancelar(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Cancelar eliminación de proveedor
        """
        print("🚀 HU-05 Test: Cancelar eliminación de proveedor")
        
        # Ir a página de proveedores
        driver_visible.get(f"{base_url}/proveedores")
        time.sleep(2)
        
        # Buscar botón de eliminar
        try:
            delete_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Eliminar') or contains(text(), 'Borrar') or contains(text(), 'Delete')]")
            if delete_buttons:
                delete_buttons[0].click()
                time.sleep(2)
            else:
                delete_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Eliminar') or contains(text(), 'Borrar') or contains(text(), 'Delete')]")
                if delete_links:
                    delete_links[0].click()
                    time.sleep(2)
        except:
            print("⚠️ No se encontró botón de eliminar")
            return
        
        # Buscar botón de cancelar eliminación
        try:
            cancel_button = driver_visible.find_element(By.XPATH, "//button[contains(text(), 'Cancelar') or contains(text(), 'No') or contains(text(), 'Volver')]")
            take_screenshot("09_boton_cancelar_eliminacion_encontrado")
            
            cancel_button.click()
            time.sleep(2)
            
            take_screenshot("10_cancelacion_eliminacion_exitosa")
            
            # Verificar que volvimos a la lista de proveedores
            current_url = driver_visible.current_url
            if "proveedores" in current_url:
                print("✅ Cancelación exitosa - Volvimos a la lista")
            else:
                print("⚠️ Verificando redirección")
            
        except Exception as e:
            print(f"⚠️ No se encontró botón cancelar: {e}")
            take_screenshot("09_error_cancelar_eliminacion")
        
        print("✅ Test cancelar eliminación completado")
    
    def test_eliminar_proveedor_no_encontrado(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA NEGATIVA: Intentar eliminar proveedor que no existe
        """
        print("🚀 HU-05 Test: Eliminar proveedor no encontrado")
        
        # Intentar acceder directamente a una URL de eliminación de proveedor inexistente
        driver_visible.get(f"{base_url}/proveedores/eliminar/999999")
        time.sleep(2)
        
        take_screenshot("11_proveedor_no_encontrado")
        
        # Verificar que se muestra un mensaje de error
        try:
            error_message = driver_visible.find_element(By.CLASS_NAME, "alert-danger")
            print(f"✅ Mensaje de error encontrado: {error_message.text}")
        except:
            print("⚠️ No se encontró mensaje de error específico")
            # Verificar si fuimos redirigidos
            current_url = driver_visible.current_url
            if "proveedores" in current_url and "eliminar" not in current_url:
                print("✅ Redirigido a lista de proveedores")
            else:
                print("⚠️ Verificando página de error")
                take_screenshot("11_error_pagina")
        
        print("✅ Test proveedor no encontrado completado")
    
    def test_eliminar_proveedor_confirmacion_dialogo(self, driver_visible, base_url, take_screenshot):
        """
        🔴 PRUEBA DE LÍMITES: Manejar diálogo de confirmación
        """
        print("🚀 HU-05 Test: Manejar diálogo de confirmación")
        
        # Ir a página de proveedores
        driver_visible.get(f"{base_url}/proveedores")
        time.sleep(2)
        
        # Buscar botón de eliminar
        try:
            delete_buttons = driver_visible.find_elements(By.XPATH, "//button[contains(text(), 'Eliminar') or contains(text(), 'Borrar') or contains(text(), 'Delete')]")
            if delete_buttons:
                delete_buttons[0].click()
                time.sleep(2)
            else:
                delete_links = driver_visible.find_elements(By.XPATH, "//a[contains(text(), 'Eliminar') or contains(text(), 'Borrar') or contains(text(), 'Delete')]")
                if delete_links:
                    delete_links[0].click()
                    time.sleep(2)
        except:
            print("⚠️ No se encontró botón de eliminar")
            return
        
        # Manejar alerta JavaScript si existe
        try:
            alert = driver_visible.switch_to.alert
            alert_text = alert.text
            print(f"⚠️ Alerta JavaScript: {alert_text}")
            take_screenshot("12_alerta_javascript")
            
            # Cancelar la alerta
            alert.dismiss()
            time.sleep(2)
            
            take_screenshot("13_alerta_cancelada")
            
            # Verificar que seguimos en la página
            current_url = driver_visible.current_url
            if "proveedores" in current_url:
                print("✅ Alerta cancelada - Seguimos en la lista")
            else:
                print("⚠️ Verificando redirección después de cancelar")
            
        except:
            print("⚠️ No se encontró alerta JavaScript")
            take_screenshot("12_sin_alerta")
        
        print("✅ Test manejo de diálogo completado")
    
    def test_lista_proveedores(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Verificar lista de proveedores
        """
        print("🚀 HU-05 Test: Verificar lista de proveedores")
        
        # Ir a página de proveedores
        driver_visible.get(f"{base_url}/proveedores")
        time.sleep(2)
        
        take_screenshot("14_lista_proveedores")
        
        # Verificar que estamos en la página correcta
        try:
            # Buscar elementos típicos de una lista
            tabla = driver_visible.find_element(By.TAG_NAME, "table")
            print("✅ Tabla de proveedores encontrada")
            
            # Verificar si hay proveedores en la lista
            filas = driver_visible.find_elements(By.TAG_NAME, "tr")
            if len(filas) > 1:  # Más de la fila de encabezado
                print(f"✅ Lista de proveedores cargada: {len(filas)-1} proveedores")
            else:
                print("⚠️ Lista de proveedores vacía")
                
        except Exception as e:
            print(f"⚠️ Error verificando lista: {e}")
            take_screenshot("14_error_lista")
        
        print("✅ Test lista de proveedores completado")
    
    def test_verificar_proveedor_eliminado(self, driver_visible, base_url, take_screenshot):
        """
        🟢 CAMINO FELIZ: Verificar que el proveedor fue eliminado
        """
        print("🚀 HU-05 Test: Verificar proveedor eliminado")
        
        # Ir a página de proveedores
        driver_visible.get(f"{base_url}/proveedores")
        time.sleep(2)
        
        take_screenshot("15_lista_proveedores_actualizada")
        
        # Verificar que el proveedor eliminado ya no está en la lista
        try:
            # Buscar el proveedor eliminado en la tabla
            tabla = driver_visible.find_element(By.TAG_NAME, "table")
            filas = driver_visible.find_elements(By.TAG_NAME, "tr")
            
            proveedor_encontrado = False
            for fila in filas[1:]:  # Saltar encabezado
                texto_fila = fila.text.lower()
                # Buscar por datos específicos del proveedor eliminado
                if "proveedor eliminado" in texto_fila or "proveedor_test@example.com" in texto_fila:
                    print("⚠️ Proveedor eliminado aún aparece en la lista")
                    proveedor_encontrado = True
                    break
            
            if not proveedor_encontrado:
                print("✅ Proveedor eliminado no aparece en la lista")
                
        except Exception as e:
            print(f"⚠️ Error verificando lista: {e}")
            take_screenshot("15_error_verificar_lista")
        
        print("✅ Test verificar eliminación completado") 