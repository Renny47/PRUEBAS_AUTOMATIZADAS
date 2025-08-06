#!/usr/bin/env python3
"""
Script simple para crear el usuario administrador
"""

from app import app, db, Usuario

def main():
    print("=== Creando Usuario Administrador ===\n")
    
    with app.app_context():
        # Crear las tablas si no existen
        db.create_all()
        
        # Verificar si el usuario admin ya existe
        admin_user = Usuario.query.filter_by(username='admin').first()
        
        if admin_user:
            print("El usuario admin ya existe. Actualizando datos...")
            admin_user.set_password('admin123')
            admin_user.rol = 'admin'
            admin_user.activo = True
            admin_user.nombre_completo = 'Administrador del Sistema'
            admin_user.email = 'admin@sistema.com'
            db.session.commit()
        else:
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
        
        print("✅ Usuario administrador configurado!")
        print("   Username: admin")
        print("   Password: admin123")
        
        # Verificar que se puede consultar
        user = Usuario.query.filter_by(username='admin').first()
        if user:
            print("✅ Usuario encontrado en la base de datos")
            print(f"   ID: {user.id}")
            print(f"   Nombre: {user.nombre_completo}")
            print(f"   Rol: {user.rol}")
            print(f"   Activo: {user.activo}")
        else:
            print("❌ Error: Usuario no encontrado en la base de datos")

if __name__ == "__main__":
    main() 