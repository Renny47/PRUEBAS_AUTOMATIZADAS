"""
Sistema de Manejo de Archivos Personalizado para el Sistema de Gestión Empresarial
Proporciona funcionalidades para manejo seguro de archivos y directorios
"""

import os
import shutil
import json
import csv
import logging
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path

class FileManager:
    """Gestor de archivos del sistema"""
    
    def __init__(self, base_path: str = "data"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(exist_ok=True)
        
        # Crear subdirectorios necesarios
        self.backup_path = self.base_path / "backups"
        self.export_path = self.base_path / "exports"
        self.temp_path = self.base_path / "temp"
        
        for path in [self.backup_path, self.export_path, self.temp_path]:
            path.mkdir(exist_ok=True)
    
    def crear_backup(self, source_path: str, backup_name: str = None) -> str:
        """
        Crear backup de un archivo o directorio
        
        Args:
            source_path: Ruta del archivo/directorio a respaldar
            backup_name: Nombre del backup (opcional)
            
        Returns:
            str: Ruta del backup creado
        """
        try:
            source = Path(source_path)
            if not source.exists():
                raise FileNotFoundError(f"El archivo/directorio {source_path} no existe")
            
            if not backup_name:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_name = f"{source.name}_{timestamp}"
            
            backup_path = self.backup_path / backup_name
            
            if source.is_file():
                shutil.copy2(source, backup_path)
            else:
                shutil.copytree(source, backup_path)
            
            logging.info(f"Backup creado exitosamente: {backup_path}")
            return str(backup_path)
            
        except Exception as e:
            logging.error(f"Error al crear backup: {e}")
            raise
    
    def exportar_datos_json(self, datos: Dict[str, Any], filename: str) -> str:
        """
        Exportar datos a formato JSON
        
        Args:
            datos: Datos a exportar
            filename: Nombre del archivo
            
        Returns:
            str: Ruta del archivo exportado
        """
        try:
            if not filename.endswith('.json'):
                filename += '.json'
            
            file_path = self.export_path / filename
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(datos, f, ensure_ascii=False, indent=2)
            
            logging.info(f"Datos exportados a JSON: {file_path}")
            return str(file_path)
            
        except Exception as e:
            logging.error(f"Error al exportar datos JSON: {e}")
            raise
    
    def exportar_datos_csv(self, datos: List[Dict[str, Any]], filename: str) -> str:
        """
        Exportar datos a formato CSV
        
        Args:
            datos: Lista de diccionarios con datos
            filename: Nombre del archivo
            
        Returns:
            str: Ruta del archivo exportado
        """
        try:
            if not filename.endswith('.csv'):
                filename += '.csv'
            
            file_path = self.export_path / filename
            
            if not datos:
                raise ValueError("No hay datos para exportar")
            
            # Obtener headers del primer elemento
            headers = list(datos[0].keys())
            
            with open(file_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                writer.writerows(datos)
            
            logging.info(f"Datos exportados a CSV: {file_path}")
            return str(file_path)
            
        except Exception as e:
            logging.error(f"Error al exportar datos CSV: {e}")
            raise
    
    def leer_archivo_json(self, file_path: str) -> Dict[str, Any]:
        """
        Leer archivo JSON
        
        Args:
            file_path: Ruta del archivo JSON
            
        Returns:
            Dict[str, Any]: Datos del archivo
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            
            return datos
            
        except Exception as e:
            logging.error(f"Error al leer archivo JSON: {e}")
            raise
    
    def leer_archivo_csv(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Leer archivo CSV
        
        Args:
            file_path: Ruta del archivo CSV
            
        Returns:
            List[Dict[str, Any]]: Datos del archivo
        """
        try:
            datos = []
            
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    datos.append(row)
            
            return datos
            
        except Exception as e:
            logging.error(f"Error al leer archivo CSV: {e}")
            raise
    
    def limpiar_archivos_temporales(self, max_age_days: int = 7):
        """
        Limpiar archivos temporales antiguos
        
        Args:
            max_age_days: Edad máxima en días para archivos temporales
        """
        try:
            current_time = datetime.now()
            deleted_count = 0
            
            for file_path in self.temp_path.iterdir():
                if file_path.is_file():
                    file_age = current_time - datetime.fromtimestamp(file_path.stat().st_mtime)
                    
                    if file_age.days > max_age_days:
                        file_path.unlink()
                        deleted_count += 1
                        logging.info(f"Archivo temporal eliminado: {file_path}")
            
            logging.info(f"Limpieza completada. {deleted_count} archivos eliminados.")
            
        except Exception as e:
            logging.error(f"Error al limpiar archivos temporales: {e}")
    
    def verificar_espacio_disco(self, min_space_mb: int = 100) -> bool:
        """
        Verificar espacio disponible en disco
        
        Args:
            min_space_mb: Espacio mínimo requerido en MB
            
        Returns:
            bool: True si hay suficiente espacio
        """
        try:
            total, used, free = shutil.disk_usage(self.base_path)
            free_mb = free / (1024 * 1024)
            
            return free_mb >= min_space_mb
            
        except Exception as e:
            logging.error(f"Error al verificar espacio en disco: {e}")
            return False
    
    def crear_directorio_seguro(self, dir_path: str) -> bool:
        """
        Crear directorio de forma segura
        
        Args:
            dir_path: Ruta del directorio a crear
            
        Returns:
            bool: True si se creó exitosamente
        """
        try:
            path = Path(dir_path)
            
            # Verificar que la ruta no contenga caracteres peligrosos
            if '..' in str(path) or path.is_absolute():
                return False
            
            path.mkdir(parents=True, exist_ok=True)
            return True
            
        except Exception as e:
            logging.error(f"Error al crear directorio: {e}")
            return False
    
    def eliminar_archivo_seguro(self, file_path: str) -> bool:
        """
        Eliminar archivo de forma segura
        
        Args:
            file_path: Ruta del archivo a eliminar
            
        Returns:
            bool: True si se eliminó exitosamente
        """
        try:
            path = Path(file_path)
            
            # Verificar que el archivo existe y está dentro del directorio base
            if not path.exists() or not str(path).startswith(str(self.base_path)):
                return False
            
            path.unlink()
            logging.info(f"Archivo eliminado: {file_path}")
            return True
            
        except Exception as e:
            logging.error(f"Error al eliminar archivo: {e}")
            return False
    
    def obtener_tamaño_archivo(self, file_path: str) -> Optional[int]:
        """
        Obtener tamaño de un archivo en bytes
        
        Args:
            file_path: Ruta del archivo
            
        Returns:
            Optional[int]: Tamaño en bytes, None si hay error
        """
        try:
            path = Path(file_path)
            if path.exists():
                return path.stat().st_size
            return None
            
        except Exception as e:
            logging.error(f"Error al obtener tamaño de archivo: {e}")
            return None
    
    def listar_archivos(self, directory: str = None, extension: str = None) -> List[str]:
        """
        Listar archivos en un directorio
        
        Args:
            directory: Directorio a listar (opcional)
            extension: Extensión de archivos a filtrar (opcional)
            
        Returns:
            List[str]: Lista de rutas de archivos
        """
        try:
            if directory:
                dir_path = Path(directory)
            else:
                dir_path = self.base_path
            
            if not dir_path.exists():
                return []
            
            archivos = []
            
            for file_path in dir_path.iterdir():
                if file_path.is_file():
                    if extension and not file_path.name.endswith(extension):
                        continue
                    archivos.append(str(file_path))
            
            return archivos
            
        except Exception as e:
            logging.error(f"Error al listar archivos: {e}")
            return []
    
    def copiar_archivo_seguro(self, source: str, destination: str) -> bool:
        """
        Copiar archivo de forma segura
        
        Args:
            source: Ruta del archivo origen
            destination: Ruta del archivo destino
            
        Returns:
            bool: True si se copió exitosamente
        """
        try:
            source_path = Path(source)
            dest_path = Path(destination)
            
            # Verificar que el archivo origen existe
            if not source_path.exists():
                return False
            
            # Verificar que el destino esté dentro del directorio base
            if not str(dest_path).startswith(str(self.base_path)):
                return False
            
            # Crear directorio de destino si no existe
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            
            shutil.copy2(source_path, dest_path)
            logging.info(f"Archivo copiado: {source} -> {destination}")
            return True
            
        except Exception as e:
            logging.error(f"Error al copiar archivo: {e}")
            return False 