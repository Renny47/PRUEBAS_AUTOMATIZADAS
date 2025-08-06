"""
Sistema de Seguridad Personalizado para el Sistema de Gestión Empresarial
Proporciona funcionalidades de seguridad, auditoría y control de acceso
"""

import hashlib
import secrets
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging
from .logging_utils import log_security_event, log_user_activity

class SecurityManager:
    """Gestor de seguridad del sistema"""
    
    def __init__(self):
        self.failed_login_attempts = {}  # {ip: {'count': int, 'last_attempt': datetime}}
        self.active_sessions = {}  # {session_id: {'user_id': int, 'created': datetime, 'last_activity': datetime}}
        self.max_failed_attempts = 5
        self.lockout_duration = timedelta(minutes=15)
        self.session_timeout = timedelta(hours=2)
        
    def registrar_acceso_exitoso(self, user_id: int, ip_address: str = None):
        """
        Registrar acceso exitoso de usuario
        
        Args:
            user_id: ID del usuario
            ip_address: Dirección IP del usuario
        """
        try:
            # Limpiar intentos fallidos para esta IP
            if ip_address and ip_address in self.failed_login_attempts:
                del self.failed_login_attempts[ip_address]
            
            # Registrar evento de seguridad
            log_security_event(
                event_type='login_success',
                user_id=user_id,
                ip_address=ip_address,
                details={'timestamp': datetime.now().isoformat()}
            )
            
            # Registrar actividad de usuario
            log_user_activity(
                user_id=user_id,
                action='login_success',
                details={'ip_address': ip_address}
            )
            
        except Exception as e:
            logging.error(f"Error al registrar acceso exitoso: {e}")
    
    def registrar_intento_fallido(self, username: str, ip_address: str = None):
        """
        Registrar intento de acceso fallido
        
        Args:
            username: Nombre de usuario intentado
            ip_address: Dirección IP del intento
        """
        try:
            if not ip_address:
                return
            
            current_time = datetime.now()
            
            # Verificar si la IP está bloqueada
            if self.esta_ip_bloqueada(ip_address):
                log_security_event(
                    event_type='login_attempt_blocked',
                    ip_address=ip_address,
                    details={'username': username, 'reason': 'IP bloqueada'}
                )
                return
            
            # Registrar intento fallido
            if ip_address not in self.failed_login_attempts:
                self.failed_login_attempts[ip_address] = {
                    'count': 0,
                    'last_attempt': current_time
                }
            
            self.failed_login_attempts[ip_address]['count'] += 1
            self.failed_login_attempts[ip_address]['last_attempt'] = current_time
            
            # Verificar si se debe bloquear la IP
            if self.failed_login_attempts[ip_address]['count'] >= self.max_failed_attempts:
                log_security_event(
                    event_type='ip_blocked',
                    ip_address=ip_address,
                    details={
                        'username': username,
                        'failed_attempts': self.failed_login_attempts[ip_address]['count']
                    }
                )
            
            # Registrar evento de seguridad
            log_security_event(
                event_type='login_failed',
                ip_address=ip_address,
                details={
                    'username': username,
                    'failed_attempts': self.failed_login_attempts[ip_address]['count']
                }
            )
            
        except Exception as e:
            logging.error(f"Error al registrar intento fallido: {e}")
    
    def esta_ip_bloqueada(self, ip_address: str) -> bool:
        """
        Verificar si una IP está bloqueada
        
        Args:
            ip_address: Dirección IP a verificar
            
        Returns:
            bool: True si la IP está bloqueada
        """
        if ip_address not in self.failed_login_attempts:
            return False
        
        failed_data = self.failed_login_attempts[ip_address]
        
        # Verificar si ha pasado el tiempo de bloqueo
        if datetime.now() - failed_data['last_attempt'] > self.lockout_duration:
            del self.failed_login_attempts[ip_address]
            return False
        
        # Verificar si se alcanzó el máximo de intentos
        return failed_data['count'] >= self.max_failed_attempts
    
    def crear_sesion(self, user_id: int) -> str:
        """
        Crear una nueva sesión para un usuario
        
        Args:
            user_id: ID del usuario
            
        Returns:
            str: ID de la sesión creada
        """
        try:
            session_id = secrets.token_urlsafe(32)
            current_time = datetime.now()
            
            self.active_sessions[session_id] = {
                'user_id': user_id,
                'created': current_time,
                'last_activity': current_time
            }
            
            log_user_activity(
                user_id=user_id,
                action='session_created',
                details={'session_id': session_id}
            )
            
            return session_id
            
        except Exception as e:
            logging.error(f"Error al crear sesión: {e}")
            return None
    
    def validar_sesion(self, session_id: str) -> Optional[int]:
        """
        Validar una sesión activa
        
        Args:
            session_id: ID de la sesión a validar
            
        Returns:
            Optional[int]: ID del usuario si la sesión es válida, None en caso contrario
        """
        try:
            if session_id not in self.active_sessions:
                return None
            
            session_data = self.active_sessions[session_id]
            current_time = datetime.now()
            
            # Verificar si la sesión ha expirado
            if current_time - session_data['last_activity'] > self.session_timeout:
                self.eliminar_sesion(session_id)
                return None
            
            # Actualizar última actividad
            session_data['last_activity'] = current_time
            
            return session_data['user_id']
            
        except Exception as e:
            logging.error(f"Error al validar sesión: {e}")
            return None
    
    def eliminar_sesion(self, session_id: str):
        """
        Eliminar una sesión
        
        Args:
            session_id: ID de la sesión a eliminar
        """
        try:
            if session_id in self.active_sessions:
                user_id = self.active_sessions[session_id]['user_id']
                
                log_user_activity(
                    user_id=user_id,
                    action='session_terminated',
                    details={'session_id': session_id}
                )
                
                del self.active_sessions[session_id]
                
        except Exception as e:
            logging.error(f"Error al eliminar sesión: {e}")
    
    def registrar_cierre_sesion(self, user_id: int):
        """
        Registrar cierre de sesión de usuario
        
        Args:
            user_id: ID del usuario
        """
        try:
            log_user_activity(
                user_id=user_id,
                action='logout',
                details={'timestamp': datetime.now().isoformat()}
            )
            
            log_security_event(
                event_type='logout',
                user_id=user_id
            )
            
        except Exception as e:
            logging.error(f"Error al registrar cierre de sesión: {e}")
    
    def limpiar_sesiones_expiradas(self):
        """Limpiar sesiones que han expirado"""
        try:
            current_time = datetime.now()
            expired_sessions = []
            
            for session_id, session_data in self.active_sessions.items():
                if current_time - session_data['last_activity'] > self.session_timeout:
                    expired_sessions.append(session_id)
            
            for session_id in expired_sessions:
                self.eliminar_sesion(session_id)
                
        except Exception as e:
            logging.error(f"Error al limpiar sesiones expiradas: {e}")
    
    def generar_token_seguro(self, longitud: int = 32) -> str:
        """
        Generar token seguro
        
        Args:
            longitud: Longitud del token
            
        Returns:
            str: Token generado
        """
        return secrets.token_urlsafe(longitud)
    
    def hashear_password(self, password: str) -> str:
        """
        Hashear contraseña de forma segura
        
        Args:
            password: Contraseña en texto plano
            
        Returns:
            str: Hash de la contraseña
        """
        salt = secrets.token_hex(16)
        hash_obj = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
        return f"{salt}${hash_obj.hex()}"
    
    def verificar_password(self, password: str, hash_almacenado: str) -> bool:
        """
        Verificar contraseña contra hash almacenado
        
        Args:
            password: Contraseña en texto plano
            hash_almacenado: Hash almacenado
            
        Returns:
            bool: True si la contraseña es correcta
        """
        try:
            salt, hash_hex = hash_almacenado.split('$')
            hash_obj = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
            return hash_obj.hex() == hash_hex
        except Exception:
            return False 