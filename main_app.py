#!/usr/bin/env python3
"""
Sistema de Gestión Empresarial - Aplicación Principal
Sistema modular para gestión de clientes, proveedores y usuarios
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
import logging
from datetime import datetime

# Configuración de logging personalizada
from utilities.logging_utils import setup_logging
from utilities.security_utils import SecurityManager
from utilities.validation_utils import DataValidator

# Importar componentes del core
from core.database_manager import DatabaseManager
from core.auth_system import AuthenticationSystem
from core.business_logic import BusinessLogicManager

# Importar modelos de datos
from data_models.user_model import User
from data_models.customer_model import Customer
from data_models.supplier_model import Supplier
from data_models.audit_model import AuditLog

# Configuración de la aplicación
app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu_clave_secreta_aqui_cambiala_en_produccion'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mssql+pyodbc:///?odbc_connect=DRIVER={SQL Server};SERVER=localhost;DATABASE=SistemaGestion;Trusted_Connection=yes;'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar componentes
db = SQLAlchemy(app)
security_manager = SecurityManager()
data_validator = DataValidator()
business_logic = BusinessLogicManager()

# Configurar logging
setup_logging()

# Registrar modelos con la base de datos
with app.app_context():
    db.create_all()

@app.route('/')
def dashboard_principal():
    """Dashboard principal del sistema"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        # Obtener estadísticas del dashboard
        estadisticas = business_logic.obtener_estadisticas_dashboard()
        return render_template('dashboard/main_dashboard.html', 
                             estadisticas=estadisticas,
                             usuario_actual=session.get('username'))
    except Exception as e:
        logging.error(f"Error en dashboard principal: {e}")
        flash('Error al cargar el dashboard', 'error')
        return render_template('dashboard/main_dashboard.html')

@app.route('/autenticacion')
def pagina_autenticacion():
    """Página de autenticación"""
    return render_template('auth/login_page.html')

@app.route('/autenticacion/verificar', methods=['POST'])
def verificar_credenciales():
    """Verificar credenciales de usuario"""
    try:
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validar datos de entrada
        if not data_validator.validar_credenciales(username, password):
            flash('Credenciales inválidas', 'error')
            return redirect(url_for('pagina_autenticacion'))
        
        # Verificar usuario en base de datos
        usuario = User.query.filter_by(username=username).first()
        
        if usuario and usuario.verificar_password(password):
            session['user_id'] = usuario.id
            session['username'] = usuario.username
            session['rol'] = usuario.rol
            
            # Registrar acceso exitoso
            security_manager.registrar_acceso_exitoso(usuario.id)
            
            flash('Autenticación exitosa', 'success')
            return redirect(url_for('dashboard_principal'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
            return redirect(url_for('pagina_autenticacion'))
            
    except Exception as e:
        logging.error(f"Error en verificación de credenciales: {e}")
        flash('Error en el sistema de autenticación', 'error')
        return redirect(url_for('pagina_autenticacion'))

@app.route('/registro')
def pagina_registro():
    """Página de registro de usuarios"""
    return render_template('auth/register_page.html')

@app.route('/registro/crear', methods=['POST'])
def crear_nuevo_usuario():
    """Crear nuevo usuario en el sistema"""
    try:
        datos_usuario = {
            'nombre_completo': request.form.get('nombre_completo'),
            'username': request.form.get('username'),
            'email': request.form.get('email'),
            'password': request.form.get('password'),
            'confirm_password': request.form.get('confirm_password')
        }
        
        # Validar datos del formulario
        if not data_validator.validar_datos_registro(datos_usuario):
            flash('Datos de registro inválidos', 'error')
            return redirect(url_for('pagina_registro'))
        
        # Verificar si el usuario ya existe
        if User.query.filter_by(username=datos_usuario['username']).first():
            flash('El nombre de usuario ya existe', 'error')
            return redirect(url_for('pagina_registro'))
        
        if User.query.filter_by(email=datos_usuario['email']).first():
            flash('El correo electrónico ya está registrado', 'error')
            return redirect(url_for('pagina_registro'))
        
        # Crear nuevo usuario
        nuevo_usuario = User(
            nombre_completo=datos_usuario['nombre_completo'],
            username=datos_usuario['username'],
            email=datos_usuario['email'],
            rol='usuario'
        )
        nuevo_usuario.establecer_password(datos_usuario['password'])
        
        db.session.add(nuevo_usuario)
        db.session.commit()
        
        flash('Usuario registrado exitosamente', 'success')
        return redirect(url_for('pagina_autenticacion'))
        
    except Exception as e:
        logging.error(f"Error en creación de usuario: {e}")
        flash('Error al crear el usuario', 'error')
        return redirect(url_for('pagina_registro'))

@app.route('/cerrar_sesion')
def cerrar_sesion():
    """Cerrar sesión del usuario"""
    try:
        if 'user_id' in session:
            security_manager.registrar_cierre_sesion(session['user_id'])
        
        session.clear()
        flash('Sesión cerrada exitosamente', 'success')
        
    except Exception as e:
        logging.error(f"Error al cerrar sesión: {e}")
    
    return redirect(url_for('pagina_autenticacion'))

@app.route('/gestion/clientes')
def gestion_clientes():
    """Página de gestión de clientes"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        clientes = Customer.query.all()
        return render_template('dashboard/customer_management.html', 
                             clientes=clientes,
                             usuario_actual=session.get('username'))
    except Exception as e:
        logging.error(f"Error en gestión de clientes: {e}")
        flash('Error al cargar la gestión de clientes', 'error')
        return render_template('dashboard/customer_management.html')

@app.route('/gestion/proveedores')
def gestion_proveedores():
    """Página de gestión de proveedores"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        proveedores = Supplier.query.all()
        return render_template('dashboard/supplier_management.html', 
                             proveedores=proveedores,
                             usuario_actual=session.get('username'))
    except Exception as e:
        logging.error(f"Error en gestión de proveedores: {e}")
        flash('Error al cargar la gestión de proveedores', 'error')
        return render_template('dashboard/supplier_management.html')

# Rutas para gestión de clientes
@app.route('/clientes/crear', methods=['POST'])
def crear_cliente():
    """Crear nuevo cliente"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        datos_cliente = {
            'nombre': request.form.get('nombre'),
            'correo': request.form.get('correo'),
            'telefono': request.form.get('telefono')
        }
        
        if not data_validator.validar_datos_cliente(datos_cliente):
            flash('Datos de cliente inválidos', 'error')
            return redirect(url_for('gestion_clientes'))
        
        nuevo_cliente = Customer(**datos_cliente)
        db.session.add(nuevo_cliente)
        db.session.commit()
        
        flash('Cliente creado exitosamente', 'success')
        
    except Exception as e:
        logging.error(f"Error al crear cliente: {e}")
        flash('Error al crear el cliente', 'error')
    
    return redirect(url_for('gestion_clientes'))

@app.route('/clientes/editar/<int:id>', methods=['POST'])
def editar_cliente(id):
    """Editar cliente existente"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        cliente = Customer.query.get_or_404(id)
        datos_actualizados = {
            'nombre': request.form.get('nombre'),
            'correo': request.form.get('correo'),
            'telefono': request.form.get('telefono')
        }
        
        if not data_validator.validar_datos_cliente(datos_actualizados):
            flash('Datos de cliente inválidos', 'error')
            return redirect(url_for('gestion_clientes'))
        
        cliente.nombre = datos_actualizados['nombre']
        cliente.correo = datos_actualizados['correo']
        cliente.telefono = datos_actualizados['telefono']
        
        db.session.commit()
        flash('Cliente actualizado exitosamente', 'success')
        
    except Exception as e:
        logging.error(f"Error al editar cliente: {e}")
        flash('Error al actualizar el cliente', 'error')
    
    return redirect(url_for('gestion_clientes'))

@app.route('/clientes/eliminar/<int:id>', methods=['POST'])
def eliminar_cliente(id):
    """Eliminar cliente"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        cliente = Customer.query.get_or_404(id)
        db.session.delete(cliente)
        db.session.commit()
        flash('Cliente eliminado exitosamente', 'success')
        
    except Exception as e:
        logging.error(f"Error al eliminar cliente: {e}")
        flash('Error al eliminar el cliente', 'error')
    
    return redirect(url_for('gestion_clientes'))

# Rutas para gestión de proveedores
@app.route('/proveedores/crear', methods=['POST'])
def crear_proveedor():
    """Crear nuevo proveedor"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        datos_proveedor = {
            'nombre': request.form.get('nombre'),
            'contacto': request.form.get('contacto')
        }
        
        if not data_validator.validar_datos_proveedor(datos_proveedor):
            flash('Datos de proveedor inválidos', 'error')
            return redirect(url_for('gestion_proveedores'))
        
        nuevo_proveedor = Supplier(**datos_proveedor)
        db.session.add(nuevo_proveedor)
        db.session.commit()
        
        flash('Proveedor creado exitosamente', 'success')
        
    except Exception as e:
        logging.error(f"Error al crear proveedor: {e}")
        flash('Error al crear el proveedor', 'error')
    
    return redirect(url_for('gestion_proveedores'))

@app.route('/proveedores/eliminar/<int:id>', methods=['POST'])
def eliminar_proveedor(id):
    """Eliminar proveedor"""
    if 'user_id' not in session:
        return redirect(url_for('pagina_autenticacion'))
    
    try:
        proveedor = Supplier.query.get_or_404(id)
        db.session.delete(proveedor)
        db.session.commit()
        flash('Proveedor eliminado exitosamente', 'success')
        
    except Exception as e:
        logging.error(f"Error al eliminar proveedor: {e}")
        flash('Error al eliminar el proveedor', 'error')
    
    return redirect(url_for('gestion_proveedores'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 