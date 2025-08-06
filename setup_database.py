#!/usr/bin/env python3
"""
Script para configurar la base de datos y crear el usuario administrador
"""

import os
import sys
from app import app, db, Usuario
from werkzeug.security import generate_password_hash
from sqlalchemy import text

def create_admin_user():
    """Crear usuario administrador si no existe"""
    with app.app_context():
        # Crear las tablas si no existen
        db.create_all()
        
        # Verificar si el usuario admin ya existe
        admin_user = Usuario.query.filter_by(username='admin').first()
        
        if not admin_user:
            print("Creando usuario administrador...")
            
            # Crear usuario administrador
            admin_user = Usuario(
                username='admin',
                email='admin@sistema.com',
                nombre_completo='Administrador del Sistema',
                rol='admin',
                activo=True
            )
            admin_user.set_password('admin123')
            
            # Guardar en la base de datos
            db.session.add(admin_user)
            db.session.commit()
            
            print("✅ Usuario administrador creado exitosamente!")
            print("   Username: admin")
            print("   Password: admin123")
        else:
            print("✅ Usuario administrador ya existe")
            print("   Username: admin")
            print("   Password: admin123")
        
        # Verificar que el usuario se puede autenticar
        if admin_user.check_password('admin123'):
            print("✅ Credenciales verificadas correctamente")
        else:
            print("❌ Error: Las credenciales no son correctas")
            return False
        
        return True

def check_database_connection():
    """Verificar conexión a la base de datos"""
    try:
        with app.app_context():
            # Intentar una consulta simple
            db.session.execute(text('SELECT 1'))
            print("✅ Conexión a la base de datos exitosa")
            return True
    except Exception as e:
        print(f"❌ Error de conexión a la base de datos: {e}")
        print("\nVerifica que:")
        print("1. SQL Server esté ejecutándose")
        print("2. La base de datos 'SistemaGestion' exista")
        print("3. Las credenciales de conexión sean correctas")
        return False

def main():
    print("=== Configurador de Base de Datos ===\n")
    
    # Verificar conexión a la base de datos
    if not check_database_connection():
        sys.exit(1)
    
    # Crear usuario administrador
    if create_admin_user():
        print("\n✅ Base de datos configurada correctamente!")
        print("Ahora puedes ejecutar los tests con:")
        print("python -m pytest tests -v")
    else:
        print("\n❌ Error configurando la base de datos")
        sys.exit(1)

if __name__ == "__main__":
    main() 