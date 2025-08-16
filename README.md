# Sistema de Gestión de Registro

Un sistema web completo para la gestión de clientes, categorías, proveedores y usuarios con sistema de autenticación avanzado y control de permisos basado en roles.

## 🚀 Características Principales

- **Sistema de Autenticación Avanzado**: Login y registro de usuarios con roles
- **Control de Acceso Basado en Roles (RBAC)**: Sistema completo de permisos
- **Gestión de Usuarios**: CRUD completo para usuarios del sistema
- **Gestión de Clientes**: CRUD completo para clientes
- **Gestión de Categorías**: CRUD completo para categorías
- **Gestión de Proveedores**: CRUD completo para proveedores
- **Dashboard Inteligente**: Vista general con estadísticas en tiempo real
- **Interfaz Moderna**: Diseño responsive con Bootstrap 5 y Font Awesome
- **Base de Datos**: SQL Server con SQLAlchemy ORM
- **Auditoría**: Sistema de logs para acciones de usuarios
- **Gestión de Sesiones**: Control avanzado de sesiones de usuario

## 🔐 Sistema de Autenticación y Autorización

### Usuario Administrador por Defecto
- **Usuario**: `admin`
- **Contraseña**: `admin123`
- **Rol**: Administrador (acceso completo al sistema)

### Sistema de Roles Implementado

1. **Administrador**: Acceso completo a todas las funcionalidades
2. **Supervisor**: Acceso a la mayoría de funcionalidades (crear, leer, editar)
3. **Usuario**: Acceso limitado a funcionalidades básicas (solo lectura)
4. **Auditor**: Solo lectura y reportes del sistema

### Funcionalidades de Autenticación

1. **Login Seguro**: Acceso con validación de credenciales
2. **Registro de Usuarios**: Creación de nuevas cuentas con asignación de roles
3. **Logout**: Cierre de sesión seguro
4. **Protección de Rutas**: Todas las páginas requieren autenticación
5. **Control de Permisos**: Verificación granular de permisos por módulo y acción
6. **Gestión de Sesiones**: Control de sesiones activas y expiración

## 🛠️ Instalación

### Prerrequisitos
- Python 3.11 o superior
- SQL Server con ODBC Driver 17
- Base de datos `SistemaGestion`

### Instalación de Dependencias

```bash
# Usando pip
pip install -r requirements.txt

# O usando uv (recomendado)
uv sync
```

### Configuración de Base de Datos

1. **Instalar SQL Server** y configurar la instancia
2. **Crear base de datos** llamada `SistemaGestion`
3. **Instalar ODBC Driver 17** for SQL Server
4. **Ejecutar scripts SQL** para crear las tablas del sistema

### Scripts SQL Requeridos

El sistema requiere la ejecución de scripts SQL para crear:

- Tabla `usuarios` (con columna `rol_id`)
- Tabla `roles` (Administrador, Supervisor, Usuario, Auditor)
- Tabla `permisos` (permisos granulares por módulo)
- Tabla `roles_permisos` (relación muchos a muchos)
- Tabla `sesiones_usuario` (gestión de sesiones)
- Tabla `auditoria_usuarios` (logs de auditoría)

### Configuración de Conexión

Edita las siguientes líneas en `app.py` según tu configuración:

```python
params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=TU_SERVIDOR\\SQLEXPRESS;" 
    "DATABASE=SistemaGestion;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
```

## 🚀 Ejecución

```bash
# Activar entorno virtual (si usas uno)
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Ejecutar la aplicación
python app.py
```

El sistema estará disponible en: `http://localhost:5000`

## 📁 Estructura del Proyecto

```
sistema_gestion_registro/
├── app.py                    # Aplicación principal Flask
├── main.py                   # Punto de entrada alternativo
├── pyproject.toml           # Configuración de dependencias
├── requirements.txt          # Dependencias de Python
├── templates/                # Plantillas HTML
│   ├── base.html            # Plantilla base con navegación
│   ├── login.html           # Página de login
│   ├── registro.html        # Página de registro
│   ├── index.html           # Dashboard principal
│   ├── usuarios.html        # Gestión de usuarios y roles
│   ├── clientes.html        # Gestión de clientes
│   ├── categorias.html      # Gestión de categorías
│   └── proveedores.html     # Gestión de proveedores
├── static/                   # Archivos estáticos
│   ├── css/
│   │   └── style.css        # Estilos personalizados
│   └── js/
│       └── app.js           # JavaScript personalizado
└── README.md                 # Este archivo
```

## 🔧 Modelos de Base de Datos

### Usuario (Actualizado)
- `id`: Identificador único
- `username`: Nombre de usuario (único)
- `email`: Correo electrónico (único)
- `password_hash`: Contraseña encriptada
- `nombre_completo`: Nombre completo del usuario
- `telefono`: Número de teléfono
- `rol_id`: ID del rol asignado (clave foránea)
- `activo`: Estado de la cuenta
- `fecha_creacion`: Fecha de creación
- `ultimo_acceso`: Último acceso al sistema

### Rol (Nuevo)
- `id`: Identificador único
- `nombre`: Nombre del rol (único)
- `descripcion`: Descripción del rol
- `nivel_acceso`: Nivel de acceso numérico
- `fecha_creacion`: Fecha de creación
- `activo`: Estado del rol

### Permiso (Nuevo)
- `id`: Identificador único
- `nombre`: Nombre del permiso (único)
- `descripcion`: Descripción del permiso
- `modulo`: Módulo del sistema (usuarios, clientes, etc.)
- `accion`: Acción específica (crear, leer, editar, eliminar)
- `fecha_creacion`: Fecha de creación
- `activo`: Estado del permiso

### RolPermiso (Nuevo)
- `id`: Identificador único
- `rol_id`: ID del rol (clave foránea)
- `permiso_id`: ID del permiso (clave foránea)
- `fecha_asignacion`: Fecha de asignación del permiso

### SesionUsuario (Nuevo)
- `id`: Identificador único
- `usuario_id`: ID del usuario (clave foránea)
- `token_sesion`: Token único de sesión
- `fecha_inicio`: Fecha de inicio de sesión
- `fecha_expiracion`: Fecha de expiración
- `ip_address`: Dirección IP del usuario
- `user_agent`: Información del navegador
- `activa`: Estado de la sesión

### AuditoriaUsuario (Nuevo)
- `id`: Identificador único
- `usuario_id`: ID del usuario (clave foránea)
- `accion`: Acción realizada
- `modulo`: Módulo donde se realizó la acción
- `descripcion`: Descripción detallada
- `ip_address`: Dirección IP del usuario
- `fecha_accion`: Fecha y hora de la acción

### Modelos Existentes
- **Cliente**: Gestión de clientes
- **Categoria**: Gestión de categorías
- **Proveedor**: Gestión de proveedores

## 🔒 Sistema de Seguridad Avanzado

### Control de Acceso
- **Autenticación**: Login seguro con hash de contraseñas
- **Autorización**: Verificación granular de permisos por módulo y acción
- **Roles**: Sistema de roles predefinidos con permisos específicos
- **Sesiones**: Gestión segura de sesiones con expiración

### Funciones de Seguridad
- **Verificación de Permisos**: Función `verificar_permiso(modulo, accion)`
- **Decoradores de Seguridad**: `@login_required` y `@admin_required`
- **Validación de Formularios**: Validación en frontend y backend
- **Protección CSRF**: Protección contra ataques CSRF
- **Auditoría**: Logs completos de todas las acciones de usuarios

## 🎨 Interfaz de Usuario Moderna

### Diseño y UX
- **Responsive Design**: Compatible con todos los dispositivos
- **Bootstrap 5**: Framework CSS moderno y robusto
- **Font Awesome 6**: Iconos profesionales y consistentes
- **Gradientes Modernos**: Diseño visual atractivo y profesional
- **Animaciones CSS**: Efectos hover y transiciones suaves
- **Cards Interactivas**: Interfaz de usuario intuitiva

### Componentes de UI
- **Dashboard Inteligente**: Estadísticas en tiempo real
- **Modales Responsivos**: Formularios en ventanas modales
- **Tablas Interactivas**: Gestión de datos con acciones inline
- **Formularios Validados**: Validación en tiempo real
- **Alertas Contextuales**: Mensajes de éxito, error e información

## 📊 Funcionalidades del Dashboard

### Estadísticas en Tiempo Real
- **Total de Clientes**: Contador dinámico
- **Total de Categorías**: Contador dinámico
- **Total de Proveedores**: Contador dinámico
- **Total de Usuarios**: Contador dinámico
- **Total de Roles**: Contador dinámico

### Acciones Rápidas
- **Nuevo Cliente**: Acceso directo a creación
- **Nueva Categoría**: Acceso directo a creación
- **Nuevo Proveedor**: Acceso directo a creación
- **Gestionar Usuarios**: Acceso al módulo de usuarios

### Información del Sistema
- **Características Principales**: Lista de funcionalidades
- **Actividad Reciente**: Historial de acciones del usuario

## 👥 Gestión de Usuarios

### Funcionalidades Implementadas
- **Lista de Usuarios**: Vista completa con filtros
- **Crear Usuario**: Formulario de creación con asignación de roles
- **Editar Usuario**: Modificación de datos y roles
- **Activar/Desactivar**: Control de estado de cuentas
- **Eliminar Usuario**: Eliminación segura de cuentas
- **Asignación de Roles**: Gestión de permisos por usuario

### Características del Módulo
- **Estadísticas de Usuarios**: Contadores por estado y rol
- **Validaciones**: Verificación de datos y permisos
- **Modales Responsivos**: Interfaz moderna para todas las acciones
- **Confirmaciones**: Diálogos de confirmación para acciones críticas

## 🔧 Funcionalidades Técnicas

### Backend (Flask)
- **SQLAlchemy ORM**: Mapeo objeto-relacional avanzado
- **Sistema de Rutas**: API RESTful para todas las operaciones
- **Manejo de Errores**: Gestión robusta de excepciones
- **Validación de Datos**: Verificación de integridad
- **Transacciones**: Operaciones atómicas en base de datos

### Frontend (HTML/CSS/JavaScript)
- **Templates Jinja2**: Sistema de plantillas dinámico
- **JavaScript Moderno**: Funcionalidades interactivas
- **AJAX**: Comunicación asíncrona con el servidor
- **Validación en Tiempo Real**: Feedback inmediato al usuario

## 🚀 Próximas Mejoras Planificadas

### Funcionalidades de Usuario
- [ ] Recuperación de contraseña por email
- [ ] Verificación de email en registro
- [ ] Perfil de usuario editable
- [ ] Cambio de contraseña desde perfil
- [ ] Bloqueo de cuenta por intentos fallidos

### Sistema de Auditoría
- [ ] Reportes de auditoría avanzados
- [ ] Exportación de logs en múltiples formatos
- [ ] Alertas de seguridad automáticas
- [ ] Análisis de patrones de uso

### Funcionalidades del Sistema
- [ ] API REST completa
- [ ] Integración con sistemas externos
- [ ] Backup automático de base de datos
- [ ] Sistema de notificaciones
- [ ] Dashboard personalizable por usuario

### Mejoras de UI/UX
- [ ] Tema oscuro/claro
- [ ] Personalización de colores
- [ ] Modo offline con PWA
- [ ] Aplicación móvil nativa

## 📞 Soporte y Mantenimiento

### Para Soporte Técnico
- **Documentación**: Este README y comentarios en código
- **Logs de Error**: Sistema de logging integrado
- **Base de Datos**: Scripts SQL de instalación y mantenimiento

### Mantenimiento del Sistema
- **Backup Regular**: Base de datos y archivos de configuración
- **Actualizaciones**: Dependencias y seguridad
- **Monitoreo**: Logs de sistema y auditoría
- **Optimización**: Rendimiento de base de datos y aplicación

---

**Desarrollado con ❤️ usando Flask, SQLAlchemy, Bootstrap 5 y SQL Server**

**Versión**: 2.0.0 - Sistema de Gestión con Control de Acceso Basado en Roles

**Última Actualización**: Agosto 2025 