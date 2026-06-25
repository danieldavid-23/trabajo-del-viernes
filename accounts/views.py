from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RegistroForm, LoginForm
from .models import Perfil
from categorias.models import Categoria  # Importación necesaria
import re

def register_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'✅ ¡Bienvenido a AgroSoft! Has sido registrado como {user.perfil.get_rol_display()}.')
            return redirect('accounts:dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'❌ {field}: {error}')
    else:
        form = RegistroForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, f'✅ ¡Bienvenido de vuelta {user.username}!')
                return redirect('accounts:dashboard')
            else:
                messages.error(request, '❌ Credenciales incorrectas.')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, '👋 Has cerrado sesión.')
    return redirect('accounts:login')

@login_required
def dashboard_view(request):
    context = {
        'user': request.user,
        'perfil': request.user.perfil if hasattr(request.user, 'perfil') else None,
        'total_categorias': Categoria.objects.count(),
        'categorias_activas': Categoria.objects.filter(estado='ACTIVA').count(),
    }
    
    rol = request.user.perfil.rol if hasattr(request.user, 'perfil') else 'USUARIO'
    
    if request.user.is_superuser:
        context['dashboard_title'] = '👑 Panel de Administración'
        context['dashboard_icon'] = 'fa-crown'
        context['mensaje_bienvenida'] = 'Tienes control total del sistema'
        context['es_admin'] = True
    elif rol == 'PRODUCTOR':
        context['dashboard_title'] = '🌾 Panel de Productor'
        context['dashboard_icon'] = 'fa-tractor'
        context['mensaje_bienvenida'] = 'Gestiona tus productos agrícolas'
        context['es_admin'] = False
    elif rol == 'CLIENTE':
        context['dashboard_title'] = '📊 Panel de Cliente'
        context['dashboard_icon'] = 'fa-shopping-cart'
        context['mensaje_bienvenida'] = 'Explora y compra productos agrícolas'
        context['es_admin'] = False
    else:
        context['dashboard_title'] = '👤 Mi Panel'
        context['dashboard_icon'] = 'fa-user'
        context['mensaje_bienvenida'] = 'Bienvenido a AgroSoft'
        context['es_admin'] = False
    
    return render(request, 'accounts/dashboard.html', context)

def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, '❌ Debes iniciar sesión.')
                return redirect('accounts:login')
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            if hasattr(request.user, 'perfil'):
                if request.user.perfil.rol in allowed_roles:
                    return view_func(request, *args, **kwargs)
            messages.error(request, '❌ No tienes permisos para esta acción.')
            return redirect('accounts:dashboard')
        return wrapper
    return decorator
