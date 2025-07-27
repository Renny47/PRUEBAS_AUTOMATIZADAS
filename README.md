# Sistema de Gestión de Registro

Un sistema web completo para la gestión de clientes, categorías y proveedores con sistema de autenticación integrado.

## 🚀 Características

- **Sistema de Autenticación**: Login y registro de usuarios
- **Gestión de Clientes**: CRUD completo para clientes
- **Gestión de Categorías**: CRUD completo para categorías
- **Gestión de Proveedores**: CRUD completo para proveedores
- **Dashboard**: Vista general con estadísticas
- **Interfaz Moderna**: Diseño responsive con Bootstrap 5
- **Base de Datos**: SQL Server con SQLAlchemy

## 🔐 Sistema de Login

### Usuario Administrador por Defecto
- **Usuario**: `admin`
- **Contraseña**: `admin123`
- **Rol**: Administrador

### Funcionalidades de Autenticación

1. **Login**: Acceso seguro al sistema
2. **Registro**: Creación de nuevas cuentas de usuario
3. **Logout**: Cierre de sesión seguro
4. **Protección de Rutas**: Todas las páginas requieren autenticación
5. **Roles de Usuario**: Sistema de permisos (admin/usuario)

## 🛠️ Instalación

### Prerrequisitos
- Python 3.11 o superior
- SQL Server con ODBC Driver 17
- Base de datos `SistemaGestion`

### Instalación de Dependencias

```bash
# Usando uv (recomendado)
uv sync

# O usando pip
pip install -r requirements.txt
```

### Configuración de Base de Datos

1. Asegúrate de tener SQL Server instalado y configurado
2. Crea una base de datos llamada `SistemaGestion`
3. Instala el ODBC Driver 17 for SQL Server
4. Modifica la configuración de conexión en `app.py` si es necesario

### Configuración de Conexión

Edita las siguientes líneas en `app.py` según tu configuración:

```python
params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=TU_SERVIDOR\\SQLEXPRESS;"  # Cambia por tu servidor
    "DATABASE=SistemaGestion;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
```

## 🚀 Ejecución

```bash
# Ejecutar con Python
python app.py

# O usando el archivo main
python main.py
```

El sistema estará disponible en: `http://localhost:5000`

## 📁 Estructura del Proyecto

```
sistema_gestion_registro/
├── app.py                 # Aplicación principal Flask
├── main.py               # Punto de entrada alternativo
├── pyproject.toml        # Configuración de dependencias
├── templates/            # Plantillas HTML
│   ├── base.html         # Plantilla base
│   ├── login.html        # Página de login
│   ├── registro.html     # Página de registro
│   ├── index.html        # Dashboard principal
│   ├── clientes.html     # Gestión de clientes
│   ├── categorias.html   # Gestión de categorías
│   └── proveedores.html  # Gestión de proveedores
├── static/               # Archivos estáticos
│   ├── css/
│   │   └── style.css     # Estilos personalizados
│   └── js/
│       └── app.js        # JavaScript personalizado
└── README.md             # Este archivo
```

## 🔧 Modelos de Base de Datos

### Usuario
- `id`: Identificador único
- `username`: Nombre de usuario (único)
- `email`: Correo electrónico (único)
- `password_hash`: Contraseña encriptada
- `nombre_completo`: Nombre completo del usuario
- `rol`: Rol del usuario (admin/usuario)
- `activo`: Estado de la cuenta
- `fecha_creacion`: Fecha de creación

### Cliente
- `id`: Identificador único
- `nombre`: Nombre del cliente
- `correo`: Correo electrónico (único)
- `telefono`: Número de teléfono

### Categoria
- `id`: Identificador único
- `nombre`: Nombre de la categoría (único)

### Proveedor
- `id`: Identificador único
- `nombre`: Nombre del proveedor (único)
- `contacto`: Información de contacto

## 🔒 Seguridad

- **Contraseñas Encriptadas**: Uso de Werkzeug para hash seguro
- **Sesiones**: Gestión de sesiones con Flask
- **Validación**: Validación de formularios en frontend y backend
- **Protección CSRF**: Protección contra ataques CSRF
- **Decoradores de Seguridad**: Protección de rutas con decoradores

## 🎨 Interfaz de Usuario

- **Diseño Responsive**: Compatible con dispositivos móviles
- **Bootstrap 5**: Framework CSS moderno
- **Font Awesome**: Iconos profesionales
- **Gradientes**: Diseño visual atractivo
- **Animaciones**: Efectos hover y transiciones suaves

## 📱 Características del Login

### Página de Login
- Formulario de acceso seguro
- Validación en tiempo real
- Mensajes de error informativos
- Enlace para registro de nuevos usuarios
- Credenciales de demo visibles

### Página de Registro
- Formulario completo de registro
- Validación de contraseñas
- Requisitos de contraseña visibles
- Enlace de regreso al login

### Navegación
- Menú de usuario en la barra superior
- Información del usuario logueado
- Badge de rol de administrador
- Opción de cerrar sesión

## 🚀 Próximas Mejoras

- [ ] Recuperación de contraseña
- [ ] Verificación de email
- [ ] Perfil de usuario editable
- [ ] Historial de actividades
- [ ] Exportación de datos
- [ ] API REST
- [ ] Logs de auditoría

## 📞 Soporte

Para soporte técnico o preguntas sobre el sistema, contacta al equipo de desarrollo.

---

**Desarrollado con ❤️ usando Flask y Bootstrap** 