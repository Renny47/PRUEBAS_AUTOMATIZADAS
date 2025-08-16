import os
import urllib
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

# Configuración de Flask
app = Flask(__name__)
app.secret_key = 'clave_super_secreta'

# Configuración de conexión a SQL Server con autenticación de Windows
params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=ARSH-JFKTEC120\\SQLEXPRESS;"
    "DATABASE=SistemaGestion;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)


app.config['SQLALCHEMY_DATABASE_URI'] = f"mssql+pyodbc:///?odbc_connect={params}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar base de datos
db = SQLAlchemy(app)

# Modelos
class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    email = db.Column(db.String(120), unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    nombre_completo = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'))
    activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=db.func.current_timestamp())
    ultimo_acceso = db.Column(db.DateTime)

    # Relaciones
    rol = db.relationship('Rol', backref='usuarios', lazy='joined')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Rol(db.Model):
    __tablename__ = 'roles'
    __table_args__ = {'extend_existing': True}
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    descripcion = db.Column(db.Text)
    nivel_acceso = db.Column(db.Integer, default=1)
    fecha_creacion = db.Column(db.DateTime, default=db.func.current_timestamp())
    activo = db.Column(db.Boolean, default=True)

class Permiso(db.Model):
    __tablename__ = 'permisos'
    __table_args__ = {'extend_existing': True}
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), unique=True, nullable=False)
    descripcion = db.Column(db.Text)
    modulo = db.Column(db.String(50), nullable=False)
    accion = db.Column(db.String(50), nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=db.func.current_timestamp())
    activo = db.Column(db.Boolean, default=True)

class RolPermiso(db.Model):
    __tablename__ = 'roles_permisos'
    
    id = db.Column(db.Integer, primary_key=True)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id', ondelete='CASCADE'), nullable=False)
    permiso_id = db.Column(db.Integer, db.ForeignKey('permisos.id', ondelete='CASCADE'), nullable=False)
    fecha_asignacion = db.Column(db.DateTime, default=db.func.current_timestamp())
    
    __table_args__ = (
        db.UniqueConstraint('rol_id', 'permiso_id'),
        {'extend_existing': True}
    )

class SesionUsuario(db.Model):
    __tablename__ = 'sesiones_usuario'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    token_sesion = db.Column(db.String(255), unique=True, nullable=False)
    fecha_inicio = db.Column(db.DateTime, default=db.func.current_timestamp())
    fecha_expiracion = db.Column(db.DateTime, nullable=False)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.Text)
    activa = db.Column(db.Boolean, default=True)

class AuditoriaUsuario(db.Model):
    __tablename__ = 'auditoria_usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    accion = db.Column(db.String(100), nullable=False)
    modulo = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.Text)
    ip_address = db.Column(db.String(45))
    fecha_accion = db.Column(db.DateTime, default=db.func.current_timestamp())

class Cliente(db.Model):
    __tablename__ = 'Clientes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(100), nullable=False, unique=True)
    telefono = db.Column(db.String(20))

class Categoria(db.Model):
    __tablename__ = 'Categorias'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, unique=True)

class Proveedor(db.Model):
    __tablename__ = 'Proveedores'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, unique=True)
    contacto = db.Column(db.String(100), nullable=False)

# Decorador para requerir login
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Decorador para requerir rol de administrador
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'error')
            return redirect(url_for('login'))
        
        user = Usuario.query.get(session['user_id'])
        if not user or (user.rol and user.rol.nombre != 'Administrador'):
            flash('No tienes permisos para acceder a esta página', 'error')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function

# Rutas de autenticación
@app.route('/login', methods=['GET', 'POST'])
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = Usuario.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.activo:
            session['user_id'] = user.id
            session['username'] = user.username
            session['nombre_completo'] = user.nombre_completo
            session['rol'] = user.rol.nombre if user.rol else 'usuario'
            session['rol_id'] = user.rol.id if user.rol else None
            
            # Actualizar último acceso
            user.ultimo_acceso = db.func.current_timestamp()
            db.session.commit()
            
            flash(f'Bienvenido, {user.nombre_completo}!', 'success')
            return redirect(url_for('index'))
        elif user and not user.activo:
            flash('Usuario inactivo. Contacta al administrador.', 'error')
        elif user and not user.check_password(password):
            flash('Contraseña incorrecta', 'error')
        else:
            flash('Usuario no encontrado', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Has cerrado sesión exitosamente', 'success')
    return redirect(url_for('login'))

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        nombre_completo = request.form['nombre_completo']
        
        # Validaciones
        if password != confirm_password:
            flash('Las contraseñas no coinciden', 'error')
            return render_template('registro.html')
        
        if Usuario.query.filter_by(username=username).first():
            flash('El nombre de usuario ya existe', 'error')
            return render_template('registro.html')
        
        if Usuario.query.filter_by(email=email).first():
            flash('El email ya está registrado', 'error')
            return render_template('registro.html')
        
        # Crear nuevo usuario
        # Buscar el rol 'Usuario' en la base de datos
        rol_usuario = Rol.query.filter_by(nombre='Usuario').first()
        if not rol_usuario:
            flash('Error: Rol de usuario no encontrado. Contacta al administrador.', 'error')
            return render_template('registro.html')
        
        nuevo_usuario = Usuario(
            username=username,
            email=email,
            nombre_completo=nombre_completo,
            rol_id=rol_usuario.id
        )
        nuevo_usuario.set_password(password)
        
        db.session.add(nuevo_usuario)
        db.session.commit()
        
        flash('Usuario registrado exitosamente. Puedes iniciar sesión.', 'success')
        return redirect(url_for('login'))
    
    return render_template('registro.html')

# Rutas CRUD (protegidas con login_required)

@app.route('/dashboard')
@login_required
def index():
    clientes_count = Cliente.query.count()
    categorias_count = Categoria.query.count()
    proveedores_count = Proveedor.query.count()
    usuarios_count = Usuario.query.count()
    roles_count = Rol.query.count()
    return render_template('index.html', 
                         clientes_count=clientes_count,
                         categorias_count=categorias_count,
                         proveedores_count=proveedores_count,
                         usuarios_count=usuarios_count,
                         roles_count=roles_count)

# ------------------- CLIENTES -------------------
@app.route('/clientes')
@login_required
def clientes():
    return render_template('clientes.html', clientes=Cliente.query.all())

@app.route('/clientes/crear', methods=['POST'])
@login_required
def crear_cliente():
    nombre = request.form['nombre']
    correo = request.form['correo']
    telefono = request.form['telefono']
    if Cliente.query.filter_by(correo=correo).first():
        flash("Correo ya existe", "error")
        return redirect(url_for('clientes'))
    nuevo = Cliente(nombre=nombre, correo=correo, telefono=telefono)
    db.session.add(nuevo)
    db.session.commit()
    flash("Cliente creado exitosamente", "success")
    return redirect(url_for('clientes'))

@app.route('/clientes/editar/<int:id>', methods=['POST'])
@login_required
def editar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    cliente.nombre = request.form['nombre']
    cliente.correo = request.form['correo']
    cliente.telefono = request.form['telefono']
    db.session.commit()
    flash("Cliente actualizado", "success")
    return redirect(url_for('clientes'))

@app.route('/clientes/eliminar/<int:id>', methods=['POST'])
@login_required
def eliminar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash("Cliente eliminado", "success")
    return redirect(url_for('clientes'))

# ------------------- CATEGORIAS -------------------
@app.route('/categorias')
@login_required
def categorias():
    return render_template('categorias.html', categorias=Categoria.query.all())

@app.route('/categorias/crear', methods=['POST'])
@login_required
def crear_categoria():
    nombre = request.form['nombre']
    if Categoria.query.filter_by(nombre=nombre).first():
        flash("Categoría ya existe", "error")
        return redirect(url_for('categorias'))
    nueva = Categoria(nombre=nombre)
    db.session.add(nueva)
    db.session.commit()
    flash("Categoría creada", "success")
    return redirect(url_for('categorias'))

@app.route('/categorias/editar/<int:id>', methods=['POST'])
@login_required
def editar_categoria(id):
    categoria = Categoria.query.get_or_404(id)
    categoria.nombre = request.form['nombre']
    db.session.commit()
    flash("Categoría actualizada", "success")
    return redirect(url_for('categorias'))

@app.route('/categorias/eliminar/<int:id>', methods=['POST'])
@login_required
def eliminar_categoria(id):
    categoria = Categoria.query.get_or_404(id)
    db.session.delete(categoria)
    db.session.commit()
    flash("Categoría eliminada", "success")
    return redirect(url_for('categorias'))

# ------------------- PROVEEDORES -------------------
@app.route('/proveedores')
@login_required
def proveedores():
    return render_template('proveedores.html', proveedores=Proveedor.query.all())

@app.route('/proveedores/crear', methods=['POST'])
@login_required
def crear_proveedor():
    nombre = request.form['nombre']
    contacto = request.form['contacto']
    if Proveedor.query.filter_by(nombre=nombre).first():
        flash("Proveedor ya existe", "error")
        return redirect(url_for('proveedores'))
    nuevo = Proveedor(nombre=nombre, contacto=contacto)
    db.session.add(nuevo)
    db.session.commit()
    flash("Proveedor creado", "success")
    return redirect(url_for('proveedores'))

@app.route('/proveedores/editar/<int:id>', methods=['POST'])
@login_required
def editar_proveedor(id):
    proveedor = Proveedor.query.get_or_404(id)
    proveedor.nombre = request.form['nombre']
    proveedor.contacto = request.form['contacto']
    db.session.commit()
    flash("Proveedor actualizado", "success")
    return redirect(url_for('proveedores'))

@app.route('/proveedores/eliminar/<int:id>', methods=['POST'])
@login_required
def eliminar_proveedor(id):
    proveedor = Proveedor.query.get_or_404(id)
    db.session.delete(proveedor)
    db.session.commit()
    flash("Proveedor eliminado", "success")
    return redirect(url_for('proveedores'))

# Crear tablas si no existen y verificar conexión
with app.app_context():
    try:
        from sqlalchemy import text
        db.session.execute(text('SELECT 1'))
        print("✅ Conexión exitosa a SQL Server")
        db.create_all()
        
        # Crear usuario administrador por defecto si no existe
        admin_user = Usuario.query.filter_by(username='admin').first()
        if not admin_user:
            admin = Usuario(
                username='admin',
                email='admin@sistema.com',
                nombre_completo='Administrador del Sistema',
                rol='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("✅ Usuario administrador creado - Usuario: admin, Contraseña: admin123")
        
    except Exception as e:
        print("❌ Error de conexión a SQL Server:", str(e))


# ------------------- RUN -------------------
# ============================================================================
# RUTAS PARA GESTIÓN DE USUARIOS
# ============================================================================

@app.route('/usuarios')
@login_required
def usuarios():
    """Lista todos los usuarios del sistema"""
    try:
        usuarios = Usuario.query.all()
        roles = Rol.query.all()
        
        # Contar usuarios activos e inactivos
        usuarios_activos = sum(1 for u in usuarios if u.activo)
        usuarios_inactivos = sum(1 for u in usuarios if not u.activo)
        
        return render_template('usuarios.html', 
                             usuarios=usuarios, 
                             roles=roles,
                             usuarios_activos=usuarios_activos,
                             usuarios_inactivos=usuarios_inactivos)
    except Exception as e:
        flash(f'Error al cargar usuarios: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/usuarios/crear', methods=['POST'])
@login_required
def crear_usuario():
    """Crear un nuevo usuario"""
    try:
        username = request.form['username']
        password = request.form['password']
        nombre_completo = request.form['nombre_completo']
        email = request.form.get('email') or None
        telefono = request.form.get('telefono') or None
        rol_id = request.form['rol_id']
        
        # Verificar si el username ya existe
        if Usuario.query.filter_by(username=username).first():
            flash('El nombre de usuario ya existe', 'error')
            return redirect(url_for('usuarios'))
        
        # Crear hash de la contraseña
        password_hash = generate_password_hash(password)
        
        # Crear nuevo usuario
        nuevo_usuario = Usuario(
            username=username,
            password_hash=password_hash,
            nombre_completo=nombre_completo,
            email=email,
            telefono=telefono,
            rol_id=rol_id,
            activo=True
        )
        
        db.session.add(nuevo_usuario)
        db.session.commit()
        
        flash(f'Usuario "{username}" creado exitosamente', 'success')
        return redirect(url_for('usuarios'))
        
    except Exception as e:
        db.session.rollback()
        flash(f'Error al crear usuario: {str(e)}', 'error')
        return redirect(url_for('usuarios'))

@app.route('/usuarios/<int:usuario_id>/editar', methods=['POST'])
@login_required
def editar_usuario(usuario_id):
    """Editar un usuario existente"""
    try:
        usuario = Usuario.query.get_or_404(usuario_id)
        
        # Actualizar campos
        usuario.username = request.form['username']
        usuario.nombre_completo = request.form['nombre_completo']
        usuario.email = request.form.get('email') or None
        usuario.telefono = request.form.get('telefono') or None
        usuario.rol_id = request.form['rol_id']
        usuario.activo = bool(int(request.form['activo']))
        
        # Actualizar contraseña si se proporciona
        password = request.form.get('password')
        if password:
            usuario.password_hash = generate_password_hash(password)
        
        db.session.commit()
        
        flash(f'Usuario "{usuario.username}" actualizado exitosamente', 'success')
        return redirect(url_for('usuarios'))
        
    except Exception as e:
        db.session.rollback()
        flash(f'Error al actualizar usuario: {str(e)}', 'error')
        return redirect(url_for('usuarios'))

@app.route('/usuarios/<int:usuario_id>/toggle', methods=['POST'])
@login_required
def toggle_usuario(usuario_id):
    """Activar/desactivar un usuario"""
    try:
        usuario = Usuario.query.get_or_404(usuario_id)
        
        # No permitir desactivar el usuario actual
        if usuario.id == session['user_id']:
            return jsonify({'success': False, 'message': 'No puedes desactivar tu propia cuenta'})
        
        nuevo_estado = request.json.get('activo', False)
        usuario.activo = bool(nuevo_estado)
        
        db.session.commit()
        
        accion = 'activado' if nuevo_estado else 'desactivado'
        return jsonify({'success': True, 'message': f'Usuario {accion} exitosamente'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/usuarios/<int:usuario_id>/eliminar', methods=['DELETE'])
@login_required
def eliminar_usuario(usuario_id):
    """Eliminar un usuario"""
    try:
        usuario = Usuario.query.get_or_404(usuario_id)
        
        # No permitir eliminar el usuario actual
        if usuario.id == session['user_id']:
            return jsonify({'success': False, 'message': 'No puedes eliminar tu propia cuenta'})
        
        username = usuario.username
        db.session.delete(usuario)
        db.session.commit()
        
        return jsonify({'success': True, 'message': f'Usuario "{username}" eliminado exitosamente'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================

def verificar_permiso(modulo, accion):
    """Verifica si el usuario actual tiene permiso para realizar una acción"""
    if not session.get('user_id'):
        return False
    
    try:
        usuario = Usuario.query.get(session['user_id'])
        if not usuario or not usuario.rol:
            return False
        
        # Buscar el permiso específico
        permiso = Permiso.query.filter_by(
            modulo=modulo,
            accion=accion
        ).first()
        
        if not permiso:
            return False
        
        # Verificar si el rol tiene este permiso
        tiene_permiso = RolPermiso.query.filter_by(
            rol_id=usuario.rol.id,
            permiso_id=permiso.id
        ).first()
        
        return tiene_permiso is not None
        
    except Exception:
        return False

def login_required(f):
    """Decorador para requerir login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

if __name__ == '__main__':
    app.run(debug=True)
