from django.db import models
from django.utils.text import slugify

class Categoria(models.Model):
    TIPO_PRODUCTO = [
        ('FRUTA', 'Frutas'),
        ('VERDURA', 'Verduras'),
        ('GRANO', 'Granos'),
        ('TUBERCULO', 'Tubérculos'),
        ('HORTALIZA', 'Hortalizas'),
        ('OTRO', 'Otros'),
    ]
    
    ESTADOS = [
        ('ACTIVA', 'Activa'),
        ('INACTIVA', 'Inactiva'),
    ]
    
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO_PRODUCTO, default='OTRO')
    descripcion = models.TextField(blank=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default='ACTIVA')
    icono = models.CharField(max_length=50, blank=True)
    orden = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['orden', 'nombre']
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_display()})"
