"""
Sistema de Logging Personalizado para el Sistema de Gestión Empresarial
Proporciona logging estructurado con diferentes niveles y formatos
"""

import logging
import os
from datetime import datetime
from logging.handlers import RotatingFileHandler
import json

class CustomFormatter(logging.Formatter):
    """Formateador personalizado para logs"""
    
    def format(self, record):
        # Crear estructura JSON para logs
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'level': record.levelname,
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno,
            'message': record.getMessage()
        }
        
        if hasattr(record, 'user_id'):
            log_entry['user_id'] = record.user_id
        
        if hasattr(record, 'session_id'):
            log_entry['session_id'] = record.session_id
        
        return json.dumps(log_entry, ensure_ascii=False)

def setup_logging(log_level=logging.INFO, log_file='logs/app.log'):
    """
    Configurar el sistema de logging
    
    Args:
        log_level: Nivel de logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Ruta del archivo de log
    """
    
    # Crear directorio de logs si no existe
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # Configurar logger principal
    logger = logging.getLogger('sistema_gestion_empresarial')
    logger.setLevel(log_level)
    
    # Limpiar handlers existentes
    logger.handlers.clear()
    
    # Handler para archivo con rotación
    file_handler = RotatingFileHandler(
        log_file, 
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    file_handler.setLevel(log_level)
    file_handler.setFormatter(CustomFormatter())
    
    # Handler para consola
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(module)s:%(funcName)s:%(lineno)d - %(message)s'
    )
    console_handler.setFormatter(console_formatter)
    
    # Agregar handlers al logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    # Configurar loggers específicos
    setup_security_logger()
    setup_audit_logger()
    setup_performance_logger()
    
    return logger

def setup_security_logger():
    """Configurar logger específico para eventos de seguridad"""
    security_logger = logging.getLogger('sistema_gestion_empresarial.security')
    security_logger.setLevel(logging.INFO)
    
    # Handler específico para logs de seguridad
    security_handler = RotatingFileHandler(
        'logs/security.log',
        maxBytes=5*1024*1024,  # 5MB
        backupCount=3
    )
    security_handler.setFormatter(CustomFormatter())
    security_logger.addHandler(security_handler)

def setup_audit_logger():
    """Configurar logger específico para auditoría"""
    audit_logger = logging.getLogger('sistema_gestion_empresarial.audit')
    audit_logger.setLevel(logging.INFO)
    
    # Handler específico para logs de auditoría
    audit_handler = RotatingFileHandler(
        'logs/audit.log',
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    audit_handler.setFormatter(CustomFormatter())
    audit_logger.addHandler(audit_handler)

def setup_performance_logger():
    """Configurar logger específico para métricas de rendimiento"""
    performance_logger = logging.getLogger('sistema_gestion_empresarial.performance')
    performance_logger.setLevel(logging.INFO)
    
    # Handler específico para logs de rendimiento
    performance_handler = RotatingFileHandler(
        'logs/performance.log',
        maxBytes=5*1024*1024,  # 5MB
        backupCount=3
    )
    performance_handler.setFormatter(CustomFormatter())
    performance_logger.addHandler(performance_handler)

def log_user_activity(user_id, action, details=None, session_id=None):
    """
    Registrar actividad de usuario
    
    Args:
        user_id: ID del usuario
        action: Acción realizada
        details: Detalles adicionales
        session_id: ID de la sesión
    """
    logger = logging.getLogger('sistema_gestion_empresarial.audit')
    
    record = logger.makeRecord(
        'user_activity',
        logging.INFO,
        'user_activity',
        0,
        f"Usuario {user_id} realizó acción: {action}",
        (),
        None
    )
    
    record.user_id = user_id
    record.session_id = session_id
    record.action = action
    record.details = details
    
    logger.handle(record)

def log_security_event(event_type, user_id=None, ip_address=None, details=None):
    """
    Registrar evento de seguridad
    
    Args:
        event_type: Tipo de evento (login, logout, failed_login, etc.)
        user_id: ID del usuario (opcional)
        ip_address: Dirección IP (opcional)
        details: Detalles adicionales
    """
    logger = logging.getLogger('sistema_gestion_empresarial.security')
    
    record = logger.makeRecord(
        'security_event',
        logging.WARNING,
        'security_event',
        0,
        f"Evento de seguridad: {event_type}",
        (),
        None
    )
    
    record.user_id = user_id
    record.ip_address = ip_address
    record.event_type = event_type
    record.details = details
    
    logger.handle(record)

def log_performance_metric(metric_name, value, unit=None, context=None):
    """
    Registrar métrica de rendimiento
    
    Args:
        metric_name: Nombre de la métrica
        value: Valor de la métrica
        unit: Unidad de medida (opcional)
        context: Contexto adicional (opcional)
    """
    logger = logging.getLogger('sistema_gestion_empresarial.performance')
    
    record = logger.makeRecord(
        'performance_metric',
        logging.INFO,
        'performance_metric',
        0,
        f"Métrica de rendimiento: {metric_name} = {value}{' ' + unit if unit else ''}",
        (),
        None
    )
    
    record.metric_name = metric_name
    record.value = value
    record.unit = unit
    record.context = context
    
    logger.handle(record) 