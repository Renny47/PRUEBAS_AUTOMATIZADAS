"""
Sistema de Validación Personalizado para el Sistema de Gestión Empresarial
Proporciona validaciones avanzadas para datos de entrada
"""

import re
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

class DataValidator:
    """Validador de datos del sistema"""
    
    def __init__(self):
        # Patrones de validación
        self.email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
        self.phone_pattern = re.compile(r'^[\+]?[0-9\s\-\(\)]{7,15}$')
        self.username_pattern = re.compile(r'^[a-zA-Z0-9_]{3,20}$')
        self.password_pattern = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d@$!%*?&]{8,}$')
        
        # Límites de validación
        self.max_name_length = 100
        self.max_email_length = 120
        self.max_phone_length = 20
        self.max_username_length = 20
        self.min_password_length = 8
        self.max_password_length = 128
    
    def validar_credenciales(self, username: str, password: str) -> bool:
        """
        Validar credenciales de acceso
        
        Args:
            username: Nombre de usuario
            password: Contraseña
            
        Returns:
            bool: True si las credenciales son válidas
        """
        try:
            # Validar que no estén vacíos
            if not username or not password:
                return False
            
            # Validar longitud
            if len(username) > self.max_username_length:
                return False
            
            if len(password) < self.min_password_length or len(password) > self.max_password_length:
                return False
            
            # Validar formato de username
            if not self.username_pattern.match(username):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de credenciales: {e}")
            return False
    
    def validar_datos_registro(self, datos: Dict[str, Any]) -> bool:
        """
        Validar datos de registro de usuario
        
        Args:
            datos: Diccionario con datos del formulario
            
        Returns:
            bool: True si los datos son válidos
        """
        try:
            required_fields = ['nombre_completo', 'username', 'email', 'password', 'confirm_password']
            
            # Verificar campos requeridos
            for field in required_fields:
                if field not in datos or not datos[field]:
                    return False
            
            # Validar nombre completo
            if not self.validar_nombre_completo(datos['nombre_completo']):
                return False
            
            # Validar username
            if not self.validar_username(datos['username']):
                return False
            
            # Validar email
            if not self.validar_email(datos['email']):
                return False
            
            # Validar password
            if not self.validar_password(datos['password']):
                return False
            
            # Verificar confirmación de password
            if datos['password'] != datos['confirm_password']:
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de datos de registro: {e}")
            return False
    
    def validar_datos_cliente(self, datos: Dict[str, Any]) -> bool:
        """
        Validar datos de cliente
        
        Args:
            datos: Diccionario con datos del cliente
            
        Returns:
            bool: True si los datos son válidos
        """
        try:
            required_fields = ['nombre', 'correo']
            
            # Verificar campos requeridos
            for field in required_fields:
                if field not in datos or not datos[field]:
                    return False
            
            # Validar nombre
            if not self.validar_nombre(datos['nombre']):
                return False
            
            # Validar email
            if not self.validar_email(datos['correo']):
                return False
            
            # Validar teléfono (opcional)
            if 'telefono' in datos and datos['telefono']:
                if not self.validar_telefono(datos['telefono']):
                    return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de datos de cliente: {e}")
            return False
    
    def validar_datos_proveedor(self, datos: Dict[str, Any]) -> bool:
        """
        Validar datos de proveedor
        
        Args:
            datos: Diccionario con datos del proveedor
            
        Returns:
            bool: True si los datos son válidos
        """
        try:
            required_fields = ['nombre', 'contacto']
            
            # Verificar campos requeridos
            for field in required_fields:
                if field not in datos or not datos[field]:
                    return False
            
            # Validar nombre
            if not self.validar_nombre(datos['nombre']):
                return False
            
            # Validar contacto (puede ser email o teléfono)
            if not self.validar_contacto(datos['contacto']):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de datos de proveedor: {e}")
            return False
    
    def validar_nombre_completo(self, nombre: str) -> bool:
        """
        Validar nombre completo
        
        Args:
            nombre: Nombre completo a validar
            
        Returns:
            bool: True si el nombre es válido
        """
        try:
            if not nombre or len(nombre.strip()) == 0:
                return False
            
            if len(nombre) > self.max_name_length:
                return False
            
            # Verificar que contenga al menos dos palabras
            palabras = nombre.strip().split()
            if len(palabras) < 2:
                return False
            
            # Verificar que solo contenga letras, espacios y algunos caracteres especiales
            if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\.\-]+$', nombre):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de nombre completo: {e}")
            return False
    
    def validar_nombre(self, nombre: str) -> bool:
        """
        Validar nombre simple
        
        Args:
            nombre: Nombre a validar
            
        Returns:
            bool: True si el nombre es válido
        """
        try:
            if not nombre or len(nombre.strip()) == 0:
                return False
            
            if len(nombre) > self.max_name_length:
                return False
            
            # Verificar que solo contenga letras, espacios y algunos caracteres especiales
            if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\.\-]+$', nombre):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de nombre: {e}")
            return False
    
    def validar_username(self, username: str) -> bool:
        """
        Validar nombre de usuario
        
        Args:
            username: Nombre de usuario a validar
            
        Returns:
            bool: True si el username es válido
        """
        try:
            if not username or len(username.strip()) == 0:
                return False
            
            if len(username) > self.max_username_length:
                return False
            
            # Verificar formato con regex
            if not self.username_pattern.match(username):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de username: {e}")
            return False
    
    def validar_email(self, email: str) -> bool:
        """
        Validar dirección de email
        
        Args:
            email: Email a validar
            
        Returns:
            bool: True si el email es válido
        """
        try:
            if not email or len(email.strip()) == 0:
                return False
            
            if len(email) > self.max_email_length:
                return False
            
            # Verificar formato con regex
            if not self.email_pattern.match(email):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de email: {e}")
            return False
    
    def validar_password(self, password: str) -> bool:
        """
        Validar contraseña
        
        Args:
            password: Contraseña a validar
            
        Returns:
            bool: True si la contraseña es válida
        """
        try:
            if not password:
                return False
            
            if len(password) < self.min_password_length or len(password) > self.max_password_length:
                return False
            
            # Verificar formato con regex
            if not self.password_pattern.match(password):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de password: {e}")
            return False
    
    def validar_telefono(self, telefono: str) -> bool:
        """
        Validar número de teléfono
        
        Args:
            telefono: Teléfono a validar
            
        Returns:
            bool: True si el teléfono es válido
        """
        try:
            if not telefono or len(telefono.strip()) == 0:
                return False
            
            if len(telefono) > self.max_phone_length:
                return False
            
            # Verificar formato con regex
            if not self.phone_pattern.match(telefono):
                return False
            
            return True
            
        except Exception as e:
            logging.error(f"Error en validación de teléfono: {e}")
            return False
    
    def validar_contacto(self, contacto: str) -> bool:
        """
        Validar información de contacto (email o teléfono)
        
        Args:
            contacto: Información de contacto a validar
            
        Returns:
            bool: True si el contacto es válido
        """
        try:
            if not contacto or len(contacto.strip()) == 0:
                return False
            
            # Intentar validar como email primero
            if self.validar_email(contacto):
                return True
            
            # Si no es email, validar como teléfono
            if self.validar_telefono(contacto):
                return True
            
            return False
            
        except Exception as e:
            logging.error(f"Error en validación de contacto: {e}")
            return False
    
    def sanitizar_texto(self, texto: str) -> str:
        """
        Sanitizar texto de entrada
        
        Args:
            texto: Texto a sanitizar
            
        Returns:
            str: Texto sanitizado
        """
        try:
            if not texto:
                return ""
            
            # Eliminar espacios en blanco al inicio y final
            texto = texto.strip()
            
            # Eliminar caracteres de control
            texto = ''.join(char for char in texto if ord(char) >= 32)
            
            # Limitar longitud
            if len(texto) > 1000:
                texto = texto[:1000]
            
            return texto
            
        except Exception as e:
            logging.error(f"Error en sanitización de texto: {e}")
            return ""
    
    def validar_longitud_campo(self, campo: str, max_length: int, min_length: int = 0) -> bool:
        """
        Validar longitud de un campo
        
        Args:
            campo: Campo a validar
            max_length: Longitud máxima permitida
            min_length: Longitud mínima permitida
            
        Returns:
            bool: True si la longitud es válida
        """
        try:
            if not campo:
                return min_length == 0
            
            longitud = len(campo.strip())
            return min_length <= longitud <= max_length
            
        except Exception as e:
            logging.error(f"Error en validación de longitud: {e}")
            return False 