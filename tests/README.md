# Suite de Pruebas Automatizadas - Sistema de Gestión de Registro

Esta suite de pruebas automatizadas utiliza **Selenium WebDriver** con **pytest** para probar la funcionalidad completa del sistema de gestión de registro.

## 🏗️ Estructura del Proyecto

```
tests/
├── conftest.py              # Configuración de pytest y fixtures
├── pages/                   # Page Objects
│   ├── __init__.py
│   ├── login_page.py        # Página de login
│   ├── register_page.py     # Página de registro
│   ├── clientes_page.py     # Página de gestión de clientes
│   └── proveedores_page.py  # Página de gestión de proveedores
├── test_login.py           # Pruebas de login (HU-01)
├── test_register.py        # Pruebas de registro (HU-02)
├── test_client_crud.py     # Pruebas CRUD de clientes (HU-03, HU-04)
├── test_provider_delete.py # Pruebas de eliminación de proveedores (HU-05)
└── README.md               # Este archivo
```

## 🚀 Instalación

### 1. Instalar dependencias

```bash
pip install selenium pytest webdriver-manager
```

O usando el archivo requirements.txt:

```bash
pip install -r requirements.txt
```

### 2. Configurar el entorno

- Asegúrate de que el sistema Flask esté ejecutándose en `http://localhost:5000`
- El usuario administrador debe existir con credenciales: `admin` / `admin123`

## 🧪 Ejecutar las Pruebas

### Ejecutar todas las pruebas

```bash
pytest tests --maxfail=1 --disable-warnings -q
```

### Ejecutar pruebas específicas

```bash
# Solo pruebas de login
pytest tests/test_login.py -v

# Solo pruebas de registro
pytest tests/test_register.py -v

# Solo pruebas de clientes
pytest tests/test_client_crud.py -v

# Solo pruebas de proveedores
pytest tests/test_provider_delete.py -v
```

### Opciones adicionales

```bash
# Ejecutar con más detalles
pytest tests -v

# Ejecutar y mostrar prints
pytest tests -s

# Ejecutar y generar reporte HTML
pytest tests --html=report.html --self-contained-html
```

## 📋 Casos de Prueba

### HU-01: Sistema de Login
- ✅ Login exitoso con credenciales válidas
- ✅ Login fallido con credenciales inválidas
- ✅ Login fallido con campos vacíos
- ✅ Verificación de elementos de la página
- ✅ Navegación a página de registro

### HU-02: Sistema de Registro
- ✅ Registro exitoso de nuevo usuario
- ✅ Registro fallido por contraseñas que no coinciden
- ✅ Registro fallido por username duplicado
- ✅ Registro fallido por email duplicado
- ✅ Verificación de elementos de la página
- ✅ Navegación a página de login
- ✅ Flujo completo de registro y login

### HU-03: Crear Cliente
- ✅ Crear cliente exitosamente
- ✅ Crear cliente fallido por email duplicado
- ✅ Verificación de elementos de la página

### HU-04: Editar y Eliminar Cliente
- ✅ Editar cliente exitosamente
- ✅ Eliminar cliente exitosamente
- ✅ Verificación de conteos y mensajes

### HU-05: Eliminar Proveedor
- ✅ Eliminar proveedor exitosamente
- ✅ Eliminar primer proveedor de la tabla
- ✅ Eliminar proveedor con confirmación de alerta
- ✅ Crear proveedor (prerequisito)
- ✅ Verificación de elementos de la página

## 🔧 Configuración

### Fixtures disponibles

- `driver`: WebDriver de Chrome configurado
- `base_url`: URL base del sistema (`http://localhost:5000`)
- `admin_credentials`: Credenciales del administrador
- `test_user_data`: Datos de prueba para registro
- `test_client_data`: Datos de prueba para clientes
- `test_provider_data`: Datos de prueba para proveedores

### Configuración del WebDriver

El WebDriver está configurado para ejecutar en modo headless por defecto. Para ejecutar con interfaz gráfica, modifica `conftest.py`:

```python
# Comentar esta línea en conftest.py
# chrome_options.add_argument("--headless")
```

## 📊 Reportes

### Generar reporte HTML

```bash
pytest tests --html=test_report.html --self-contained-html
```

### Generar reporte JUnit XML

```bash
pytest tests --junitxml=test_results.xml
```

## 🐛 Solución de Problemas

### Error de conexión al WebDriver

```bash
# Actualizar webdriver-manager
pip install --upgrade webdriver-manager
```

### Error de timeout

Aumentar el tiempo de espera en `conftest.py`:

```python
driver.implicitly_wait(20)  # Cambiar de 10 a 20 segundos
```

### Error de elementos no encontrados

Verificar que el sistema Flask esté ejecutándose y accesible en `http://localhost:5000`

## 📝 Notas Importantes

1. **Datos de Prueba**: Las pruebas crean y eliminan datos reales en la base de datos
2. **Orden de Ejecución**: Algunas pruebas dependen de otras (ej: eliminar requiere crear primero)
3. **Modo Headless**: Las pruebas se ejecutan sin interfaz gráfica por defecto
4. **Credenciales**: Asegúrate de que el usuario `admin` exista con contraseña `admin123`

## 🎯 Próximas Mejoras

- [ ] Pruebas de categorías
- [ ] Pruebas de navegación entre páginas
- [ ] Pruebas de logout
- [ ] Pruebas de validación de formularios
- [ ] Pruebas de responsive design
- [ ] Integración con CI/CD

---

**Desarrollado por Dev Renny Baez** 