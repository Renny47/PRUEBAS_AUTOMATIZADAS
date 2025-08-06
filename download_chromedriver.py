#!/usr/bin/env python3
"""
Script para descargar automáticamente ChromeDriver compatible con la versión de Chrome instalada
"""

import os
import sys
import zipfile
import requests
import subprocess
import json
import ssl
from pathlib import Path

# Configurar SSL para evitar problemas de certificados
ssl._create_default_https_context = ssl._create_unverified_context

def get_chrome_version():
    """Obtiene la versión de Chrome instalada"""
    try:
        # Intentar obtener la versión de Chrome en Windows
        result = subprocess.run(
            ['reg', 'query', 'HKEY_CURRENT_USER\\Software\\Google\\Chrome\\BLBeacon', '/v', 'version'],
            capture_output=True, text=True, shell=True
        )
        if result.returncode == 0:
            for line in result.stdout.split('\n'):
                if 'version' in line.lower():
                    version = line.split()[-1]
                    return version
    except:
        pass
    
    try:
        # Intentar obtener la versión desde el ejecutable
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
        
        for chrome_path in chrome_paths:
            if os.path.exists(chrome_path):
                result = subprocess.run([chrome_path, '--version'], capture_output=True, text=True)
                if result.returncode == 0:
                    version = result.stdout.strip().split()[-1]
                    return version
    except:
        pass
    
    return None

def get_chromedriver_version(chrome_version):
    """Obtiene la versión de ChromeDriver compatible"""
    try:
        # Obtener la versión mayor de Chrome
        major_version = chrome_version.split('.')[0]
        
        # Para versiones muy nuevas, usar una versión estable conocida
        if int(major_version) >= 115:
            return "138.0.7204.183"  # Versión estable más reciente
        
        # Obtener la información de versiones disponibles
        url = "https://googlechromelabs.github.io/chrome-for-testing/latest-versions-per-milestone.json"
        response = requests.get(url, timeout=10, verify=False)
        response.raise_for_status()
        
        versions_data = response.json()
        
        # Buscar la versión compatible
        if major_version in versions_data['milestones']:
            return versions_data['milestones'][major_version]['version']
        else:
            # Si no se encuentra, usar la versión estable más reciente
            return versions_data['channels']['Stable']['version']
            
    except Exception as e:
        print(f"Error obteniendo versión de ChromeDriver: {e}")
        # Usar versión estable como respaldo
        return "138.0.7204.183"

def download_chromedriver(version):
    """Descarga ChromeDriver para Windows"""
    # URLs alternativas para descargar ChromeDriver
    download_urls = [
        f"https://storage.googleapis.com/chrome-for-testing-public/{version}/win32/chromedriver-win32.zip",
        f"https://edgedl.me.gvt1.com/edgedl/chrome/chrome-for-testing/{version}/win32/chromedriver-win32.zip",
        f"https://chromedriver.storage.googleapis.com/{version}/chromedriver_win32.zip"
    ]
    
    for url in download_urls:
        try:
            print(f"Intentando descargar desde: {url}")
            
            # Configurar sesión con SSL deshabilitado
            session = requests.Session()
            session.verify = False
            
            response = session.get(url, timeout=30)
            response.raise_for_status()
            
            # Guardar el archivo ZIP
            zip_path = "chromedriver-win32.zip"
            with open(zip_path, 'wb') as f:
                f.write(response.content)
            
            # Extraer el archivo
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(".")
            
            # Buscar chromedriver.exe en diferentes ubicaciones
            chromedriver_paths = [
                "chromedriver-win32/chromedriver.exe",
                "chromedriver.exe"
            ]
            
            chromedriver_found = False
            for path in chromedriver_paths:
                if os.path.exists(path):
                    if os.path.exists("chromedriver.exe") and path != "chromedriver.exe":
                        os.remove("chromedriver.exe")
                    if path != "chromedriver.exe":
                        os.rename(path, "chromedriver.exe")
                    chromedriver_found = True
                    break
            
            # Limpiar archivos temporales
            if os.path.exists(zip_path):
                os.remove(zip_path)
            if os.path.exists("chromedriver-win32"):
                import shutil
                shutil.rmtree("chromedriver-win32")
            
            if chromedriver_found:
                print("ChromeDriver descargado exitosamente!")
                return True
            else:
                print("ChromeDriver no encontrado en el archivo extraído")
                continue
                
        except Exception as e:
            print(f"Error con URL {url}: {e}")
            continue
    
    return False

def main():
    print("=== Descargador de ChromeDriver ===")
    
    # Obtener versión de Chrome
    chrome_version = get_chrome_version()
    if not chrome_version:
        print("No se pudo detectar la versión de Chrome.")
        print("Por favor, asegúrate de que Chrome esté instalado.")
        sys.exit(1)
    
    print(f"Versión de Chrome detectada: {chrome_version}")
    
    # Obtener versión de ChromeDriver
    chromedriver_version = get_chromedriver_version(chrome_version)
    if not chromedriver_version:
        print("No se pudo obtener la versión de ChromeDriver compatible.")
        sys.exit(1)
    
    print(f"Versión de ChromeDriver a descargar: {chromedriver_version}")
    
    # Descargar ChromeDriver
    if download_chromedriver(chromedriver_version):
        print("\n✅ ChromeDriver descargado correctamente!")
        print("Ahora puedes ejecutar los tests con:")
        print("python -m pytest tests -v")
    else:
        print("\n❌ Error al descargar ChromeDriver.")
        print("Por favor, descarga manualmente desde:")
        print("https://chromedriver.chromium.org/downloads")
        sys.exit(1)

if __name__ == "__main__":
    main() 