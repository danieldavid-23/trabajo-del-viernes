# AgroSoft - Sistema de Gestión Agrícola

## Descripción del Proyecto

AgroSoft es una aplicación web desarrollada en Django para la gestión de productos agrícolas, categorizados y clientes. El sistema implementa un modelo de roles diferenciado que permite distintos niveles de acceso y funcionalidades según el tipo de usuario.

## Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.x | Lenguaje de programación |
| Django | 4.2.11 | Framework web |
| MySQL | - | Base de datos |
| Bootstrap | - | Framework CSS (plantillas) |

## Estructura del Proyecto

```
agrosoft/
├── accounts/          # Gestión de usuarios y autenticación
│   ├── models.py      # Perfil con roles (ADMIN, PRODUCTOR, CLIENTE, USUARIO)
│   ├── views.py       # Vistas de login, registro, dashboard
│   ├── forms.py       # Formularios de registro y login
│   └── urls.py        # Rutas de autenticación
├── categorias/        # Gestión de categorías de productos
│   ├── models.py      # Modelo Categoria
│   ├── views.py       # CRUD con permisos por rol
│   ├── forms.py       # Validación de categorías
│   └── urls.py        # Rutas de categorías
├── clientes/          # Gestión de clientes
│   └── models.py      # Modelo Cliente (integración tabla existente)
├── productos/         # Módulo de productos (en desarrollo)
├── ventas/           # Módulo de ventas (en desarrollo)
├── agrosoft/         # Configuración principal
│   ├── settings.py    # Configuración Django
│   └── urls.py        # Rutas principales
└── templates/         # Plantillas HTML
    └── base.html      # Template base
```

## Modelos de Datos

### Perfil (accounts/models.py)
- **Relación**: OneToOne con User de Django
- **Roles**: ADMIN, PRODUCTOR, CLIENTE, USUARIO
- **Campos adicionales**: teléfono, dirección, ciudad, fecha_registro

### Categoria (categorias/models.py)
- **Tipos**: FRUTA, VERDURA, GRANO, TUBERCULO, HORTALIZA, OTRO
- **Estados**: ACTIVA, INACTIVA
- **Campos**: nombre, slug, tipo, descripción, icono, orden

### Cliente (clientes/models.py)
- **Tabla**: website_record (tabla existente no gestionada)
- **Campos**: nombre, apellido, email, teléfono, dirección, ciudad, estado, código postal

## Roles y Permisos

| Rol | Crear Categorías | Editar Categorías | Eliminar Categorías | Observaciones |
|-----|-----------------|------------------|--------------------|---------------|
| ADMIN | ✓ | ✓ | ✓ | Acceso total |
| PRODUCTOR | ✓ | ✓ | ✗ | Gestión de productos |
| CLIENTE | ✗ | ✗ | ✗ | Solo visualización |
| USUARIO | ✗ | ✗ | ✗ | Registro básico |

## Instalación y Configuración

```bash
# 1. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate    # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar base de datos en agrosoft/settings.py
# 4. Ejecutar migraciones
python manage.py migrate

# 5. Crear superusuario
python manage.py createsuperuser

# 6. Ejecutar servidor
python manage.py runserver
```

## URLs Principales

| URL | Vista | Descripción |
|-----|-------|-------------|
| / | redirect | Redirección al listado de categorías |
| /accounts/login/ | Login | Autenticación de usuarios |
| /accounts/register/ | Registro | Registro con selección de rol |
| /accounts/dashboard/ | Dashboard | Panel según rol de usuario |
| /categorias/ | ListView | Listado de categorías |
| /admin/ | Admin | Panel de administración Django |

## Patrones de Diseño Implementados

Ver documentación en `docs/patrones-diseno.md`

1. **MVC (Model-View-Template)** - Arquitectura principal Django
2. **Mixin Pattern** - Auth mixins en vistas
3. **Decorator Pattern** - Decorador role_required
4. **Template Method Pattern** - CBV genéricas (ListView, CreateView, UpdateView, DeleteView)
5. **Proxy Pattern** - Decorador de autorización
6. **Strategy Pattern** - Validaciones de formulario personalizadas
7. **Observer Pattern** - Mensajes del sistema (Django Messages)
8. **Singleton Pattern** - Configuración Django
9. **Factory Method Pattern** - Creación de formularios
10. **Facade Pattern** - Integración con tabla existente

## Características

- [x] Registro de usuarios con roles diferenciados
- [x] Autenticación y autorización basada en roles
- [x] CRUD de categorías con permisos granulares
- [x] Dashboard dinámico según tipo de usuario
- [x] Mensajes de notificación en tiempo real
- [x] Búsqueda y paginación en listados

## Próximas Funcionalidades

- [ ] Gestión completa de productos
- [ ] Módulo de ventas y facturación
- [ ] Reportes y estadísticas
- [ ] API REST para integraciones

## Licencia

Proyecto académico - Universidad