# Documentación de Patrones de Diseño

Este directorio contiene la documentación y diagramas UML de los patrones de diseño identificados en el proyecto AgroSoft.

## Patrones Incluidos

| # | Patrón | Archivo UML | Descripción |
|---|--------|-------------|-------------|
| 1 | MVC/MTV | patrones/mvc.puml | Arquitectura Django (Model-Template-View) |
| 2 | Mixin | patrones/mixin.puml | Reutilización de funcionalidad en CBV |
| 3 | Decorator | patrones/decorator.puml | Decorador role_required |
| 4 | Template Method | patrones/template_method.puml | Override de métodos en CBV |
| 5 | Strategy | patrones/strategy.puml | Validaciones personalizadas en formularios |
| 6 | Observer | patrones/observer.puml | Framework de mensajes |
| 7 | Singleton | patrones/singleton.puml | Configuración Django |
| 8 | Factory Method | patrones/factory.puml | Creación de formularios |
| 9 | Facade | patrones/facade.puml | Integración BD tabla existente |
| 10 | Proxy | patrones/proxy.puml | Control de acceso basado en roles |

## Cómo Ver los Diagramas

1. Instalar PlantUML: `pip install plantuml`
2. Generar imágenes: `plantuml docs/patrones/*.puml`
3. O usar en línea: https://www.plantuml.com/plantuml/

## Uso

```bash
# Generar todos los diagramas
plantuml docs/patrones/*.puml docs/*.puml

# Ver diagrama específico
plantuml docs/patrones/mvc.puml
```