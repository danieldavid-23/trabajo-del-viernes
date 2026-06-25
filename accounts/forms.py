from django import forms
from django.contrib.auth.models import User
from .models import Perfil
import re

class RegistroForm(forms.ModelForm):
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Crea una contraseña segura'
        }),
        label='Contraseña'
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirma tu contraseña'
        }),
        label='Confirmar contraseña'
    )
    
    # SOLO ROLES DISPONIBLES PARA USUARIOS (EXCLUYE ADMINISTRADOR)
    ROLES_DISPONIBLES = [
        ('PRODUCTOR', '🌾 Productor Agrícola'),
        ('CLIENTE', '📊 Cliente'),
        ('USUARIO', '👤 Usuario Normal'),
    ]
    
    rol = forms.ChoiceField(
        choices=ROLES_DISPONIBLES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'rol-select'
        }),
        label='Tipo de Usuario',
        help_text='Selecciona el rol que mejor se ajuste a tu perfil'
    )
    
    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Elije un nombre de usuario'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ejemplo@correo.com'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Nombre de usuario'
        self.fields['email'].label = 'Correo electrónico'
        self.fields['username'].help_text = '''
            <small class="text-muted">
                <i class="fas fa-info-circle me-1"></i>
                Letras, números y guión bajo. Máximo 150 caracteres.
            </small>
        '''
        self.fields['password1'].help_text = '''
            <div class="password-requirements small text-muted mt-2">
                <p class="mb-1"><i class="fas fa-shield-alt me-1"></i> Tu contraseña debe tener:</p>
                <ul class="list-unstyled ps-3 mb-0">
                    <li><i class="fas fa-check-circle text-success me-1"></i> Al menos 8 caracteres</li>
                    <li><i class="fas fa-check-circle text-success me-1"></i> Al menos una letra mayúscula</li>
                    <li><i class="fas fa-check-circle text-success me-1"></i> Al menos una letra minúscula</li>
                    <li><i class="fas fa-check-circle text-success me-1"></i> Al menos un número</li>
                </ul>
                <p class="mt-1 mb-0 text-warning">
                    <i class="fas fa-exclamation-triangle me-1"></i>
                    No uses información personal o contraseñas comunes
                </p>
            </div>
        '''
        self.fields['password2'].help_text = '''
            <small class="text-muted">
                <i class="fas fa-check-double me-1"></i>
                Ingresa la misma contraseña para confirmar
            </small>
        '''
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            raise forms.ValidationError('⚠️ Solo letras, números y guión bajo.')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('⚠️ Este nombre de usuario ya está registrado.')
        return username
    
    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        if len(password) < 8:
            raise forms.ValidationError('⚠️ La contraseña debe tener al menos 8 caracteres.')
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError('⚠️ Debe tener al menos una mayúscula.')
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError('⚠️ Debe tener al menos una minúscula.')
        if not re.search(r'\d', password):
            raise forms.ValidationError('⚠️ Debe tener al menos un número.')
        return password
    
    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError('⚠️ Las contraseñas no coinciden.')
        return password2
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('⚠️ Este correo ya está registrado.')
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
            # Crear perfil con el rol seleccionado (NUNCA ADMIN)
            Perfil.objects.create(
                user=user,
                rol=self.cleaned_data['rol']
            )
        return user

class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu usuario'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu contraseña'
        })
    )
