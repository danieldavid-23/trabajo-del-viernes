# Patrones de Diseño - AgroSoft

## 1. Patrón MVC (Model-View-Template)

### Descripción
Django implementa una variante del patrón MVC conocida como MTV (Model-Template-View). Este patrón separa la lógica de negocio, la presentación y el acceso a datos.

### Diagrama UML
```plantuml
@startuml mvc
package "Django MTV" {
    class Model {
        +datos: object
        +validaciones(): boolean
    }
    
    class View {
        +procesar_solicitud(): response
        +aplicar_lógica(): context
    }
    
    class Template {
        +renderizar(context): html
    }
}

Model --> View : datos
View --> Template : contexto
Template --> View : respuesta renderizada
@enduml
```

### Aplicación en AgroSoft
- **Model**: `Categoria`, `Perfil`, `Cliente` - Manejan la lógica de datos
- **View**: Views basadas en clases genéricas (`CategoriaListView`, etc.)
- **Template**: Archivos HTML en `/templates/`

---

## 2. Patrón Mixin

### Descripción
Los mixins son clases que proporcionan funcionalidad adicional a otras clases mediante herencia múltiple. Permiten reutilizar código de manera flexible.

### Diagrama UML
```plantuml
@startuml mixin
class LoginRequiredMixin {
    +dispatch(): response
    +handle_no_permission(): redirect
}

class CategoryCRUDMixin {
    +get_context_data(): dict
    +verificar_permisos(): boolean
}

class ListView {
    +get_queryset(): queryset
}

class CreateView {
    +form_valid(): response
}

class CategoriaListView {
    +paginate_by: int
}

LoginRequiredMixin <|-- CategoriaListView
CategoryCRUDMixin <|-- CategoriaListView

ListView <|-- CategoriaListView
@enduml
```

### Aplicación en AgroSoft
```python
# categorias/views.py
class CategoriaListView(LoginRequiredMixin, ListView):
    # Combina funcionalidad de autenticación con listado
    ...
```

---

## 3. Patrón Decorator

### Descripción
Permite agregar responsabilidades a objetos dinámicamente. En Django se usa para añadir funcionalidades a vistas.

### Diagrama UML
```plantuml
@startuml decorator
class ViewFunc {
    +__call__(request): response
}

class role_required_decorator {
    -allowed_roles: list
    +__call__(view_func): wrapper
    +wrapper(request): response
}

ViewFunc <|-- role_required_decorator
@enduml
```

### Aplicación en AgroSoft
```python
# accounts/views.py
def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            # Lógica de autorización
            ...
        return wrapper
    return decorator
```

---

## 4. Patrón Template Method

### Descripción
Define el esqueleto de un algoritmo en una operación, delegando algunos pasos a las subclases. Django CBV implementa este patrón.

### Diagrama UML
```plantuml
@startuml template_method
abstract class BaseListView {
    +{abstract} get_queryset()
    +get_context_data(): dict
    +dispatch(): response
}

class CategoriaListView {
    +get_queryset(): queryset
    +get_context_data(): dict
}

BaseListView <|-- CategoriaListView
@enduml
```

### Aplicación en AgroSoft
```python
# categorias/views.py
class CategoriaListView(LoginRequiredMixin, ListView):
    def get_queryset(self):  # Template method override
        queryset = super().get_queryset()
        # Filtro personalizado
        ...
    
    def get_context_data(self, **kwargs):  # Template method override
        context = super().get_context_data(**kwargs)
        # Contexto adicional
        ...
```

---

## 5. Patrón Proxy (Autorización)

### Descripción
Proporciona un representante o sustituto de otro objeto para controlar el acceso a éste.

### Diagrama UML
```plantuml
@startuml proxy
class View {
    +execute(): response
}

class AuthProxy {
    -view: View
    +execute(): response
    +check_permissions(): boolean
}

View --> AuthProxy : protege
@enduml
```

---

## 6. Patrón Strategy (Validaciones)

### Descripción
Define una familia de algoritmos, encapsulándolos y permitiendo que sean intercambiables.

### Diagrama UML
```plantuml
@startuml strategy
class FormValidator {
    +{abstract} validate(value): boolean
}

class UsernameValidator {
    +validate(username): boolean
}

class PasswordValidator {
    +validate(password): boolean
}

class EmailValidator {
    +validate(email): boolean
}

FormValidator <|-- UsernameValidator
FormValidator <|-- PasswordValidator
FormValidator <|-- EmailValidator
@enduml
```

### Aplicación en AgroSoft
```python
# accounts/forms.py
def clean_username(self):
    # Estrategia de validación personalizada
    ...
    
def clean_password1(self):
    # Estrategia de validación de contraseña
    ...
```

---

## 7. Patrón Observer (Mensajes)

### Descripción
Define una dependencia uno a muchos entre objetos para que cuando uno cambie, todos sus dependientes sean notificados.

### Diagrama UML
```plantuml
@startuml observer
class MessageStorage {
    +add(message): void
    +get_messages(): list
}

class Message {
    +level: str
    +text: str
}

class View {
    +send_message(): void
}

View --> MessageStorage : observa
Message --> MessageStorage : notifica
@enduml
```

---

## 8. Patrón Singleton (Configuración)

### Descripción
Garantiza que una clase solo tenga una instancia y proporciona un punto global de acceso.

### Diagrama UML
```plantuml
@startuml singleton
class DjangoSettings {
    -{static} instance: DjangoSettings
    +{static} get_instance(): DjangoSettings
    +DEBUG: boolean
    +DATABASES: dict
    +INSTALLED_APPS: list
}

DjangoSettings --> DjangoSettings : singleton
@enduml
```

---

## 9. Patrón Factory Method (Forms)

### Descripción
Define una interfaz para crear objetos, pero deja que las subclases decidan qué clase instanciar.

### Diagrama UML
```plantuml
@startuml factory_method
abstract class Form {
    +{abstract} save(): model
    +is_valid(): boolean
}

class RegistroForm {
    +save(): User
}

class LoginForm {
    +{static} clean(): boolean
}

class CategoriaForm {
    +save(): Categoria
}

Form <|-- RegistroForm
Form <|-- LoginForm
Form <|-- CategoriaForm
@enduml
```

---

## 10. Patrón Facade (Integración BD)

### Descripción
Proporciona una interfaz unificada para un subsistema. Simplifica la complejidad del acceso a datos.

### Diagrama UML
```plantuml
@startuml facade
package "Subsistema BD" {
    class website_record_table
    class mysql_connection
    class raw_queries
}

class ClienteFacade {
    +get_full_name(): str
    +get_phone(): str
}

ClienteFacade --> website_record_table : oculta
ClienteFacade --> mysql_connection : simplifica
ClienteFacade --> raw_queries : abstrae

note right of Cliente
    Clase modelo que actúa como
    facade para la tabla existente
end note
@enduml
```

### Aplicación en AgroSoft
```python
# clientes/models.py
class Cliente(models.Model):
    class Meta:
        db_table = 'website_record'
        managed = False  # Facade para tabla existente
    ...
```