from django.db import models

class Cliente(models.Model):
    """Modelo basado en la tabla website_record de tu base de datos"""
    created_at = models.DateTimeField(auto_now_add=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20, db_column='phone_number')  # ✅ Nombre correcto
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    zip_code = models.CharField(max_length=10)
    
    class Meta:
        db_table = 'website_record'  # Usar la tabla existente
        managed = False  # No crear/modificar la tabla
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
    
    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
    
    @property
    def phone(self):
        """Alias para phone_number (compatibilidad)"""
        return self.phone_number