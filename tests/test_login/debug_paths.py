import pytest
import os
import time
import datetime

class TestPathDebug:
    """
    Debug de rutas para capturas
    """
    
    def test_debug_paths(self):
        """
        Debug de rutas de carpetas
        """
        print("🔍 DEBUG PATHS: Iniciando debug de rutas")
        
        # Verificar directorio actual
        current_dir = os.getcwd()
        print(f"🔍 DEBUG PATHS: Directorio actual: {current_dir}")
        
        # Verificar si existe la carpeta captures
        captures_dir = "tests/test_login/captures"
        captures_abs = os.path.abspath(captures_dir)
        print(f"🔍 DEBUG PATHS: Ruta relativa captures: {captures_dir}")
        print(f"🔍 DEBUG PATHS: Ruta absoluta captures: {captures_abs}")
        print(f"🔍 DEBUG PATHS: ¿Existe captures?: {os.path.exists(captures_dir)}")
        
        # Verificar permisos
        if os.path.exists(captures_dir):
            print(f"🔍 DEBUG PATHS: ¿Es directorio?: {os.path.isdir(captures_dir)}")
            print(f"🔍 DEBUG PATHS: ¿Es escribible?: {os.access(captures_dir, os.W_OK)}")
        
        # Crear archivo de prueba
        test_file = os.path.join(captures_dir, "test_path_debug.txt")
        try:
            with open(test_file, 'w') as f:
                f.write("Test de escritura")
            print(f"🔍 DEBUG PATHS: ✅ Archivo de prueba creado: {test_file}")
            
            # Verificar que se creó
            if os.path.exists(test_file):
                print(f"🔍 DEBUG PATHS: ✅ Archivo existe después de crear")
                os.remove(test_file)
                print(f"🔍 DEBUG PATHS: ✅ Archivo eliminado")
            else:
                print(f"🔍 DEBUG PATHS: ❌ Archivo no existe después de crear")
                
        except Exception as e:
            print(f"🔍 DEBUG PATHS: ❌ Error creando archivo: {e}")
        
        # Listar contenido actual
        print("🔍 DEBUG PATHS: Contenido actual de captures:")
        try:
            files = os.listdir(captures_dir)
            for file in files:
                file_path = os.path.join(captures_dir, file)
                size = os.path.getsize(file_path)
                print(f"   - {file} ({size} bytes)")
        except Exception as e:
            print(f"🔍 DEBUG PATHS: ❌ Error listando archivos: {e}")
        
        print("🔍 DEBUG PATHS: Debug de rutas completado")
    
    def test_debug_screenshot_path(self):
        """
        Debug específico de rutas de screenshots
        """
        print("🔍 DEBUG PATHS: Test de rutas de screenshots")
        
        # Simular la lógica del fixture
        screenshot_dir = "tests/test_login/captures"
        os.makedirs(screenshot_dir, exist_ok=True)
        
        timestamp = datetime.datetime.now().strftime("%H%M%S")
        filename = f"{screenshot_dir}/debug_path_test_{timestamp}.png"
        
        print(f"🔍 DEBUG PATHS: Nombre de archivo: {filename}")
        print(f"🔍 DEBUG PATHS: Ruta absoluta: {os.path.abspath(filename)}")
        
        # Verificar directorio padre
        parent_dir = os.path.dirname(filename)
        print(f"🔍 DEBUG PATHS: Directorio padre: {parent_dir}")
        print(f"🔍 DEBUG PATHS: ¿Existe directorio padre?: {os.path.exists(parent_dir)}")
        
        # Crear archivo de prueba
        try:
            with open(filename, 'wb') as f:
                f.write(b'fake_png_data')
            print(f"🔍 DEBUG PATHS: ✅ Archivo de prueba creado: {filename}")
            
            if os.path.exists(filename):
                size = os.path.getsize(filename)
                print(f"🔍 DEBUG PATHS: ✅ Archivo existe con tamaño: {size} bytes")
                os.remove(filename)
                print(f"🔍 DEBUG PATHS: ✅ Archivo eliminado")
            else:
                print(f"🔍 DEBUG PATHS: ❌ Archivo no existe después de crear")
                
        except Exception as e:
            print(f"🔍 DEBUG PATHS: ❌ Error creando archivo: {e}")
        
        print("🔍 DEBUG PATHS: Test de rutas de screenshots completado") 