from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Cliente
import re

@login_required
def cliente_list(request):
    """Lista de clientes con búsqueda y paginación"""
    query = request.GET.get('q', '')
    clientes = Cliente.objects.all().order_by('-created_at')
    
    if query:
        clientes = clientes.filter(
            first_name__icontains=query
        ) | clientes.filter(
            last_name__icontains=query
        ) | clientes.filter(
            email__icontains=query
        )
    
    paginator = Paginator(clientes, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'query': query,
        'total': clientes.count(),
    }
    return render(request, 'clientes/cliente_list.html', context)

@login_required
def cliente_create(request):
    """Crear un nuevo cliente"""
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone_number = request.POST.get('phone_number', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        state = request.POST.get('state', '').strip()
        zip_code = request.POST.get('zip_code', '').strip()
        
        # Validaciones con expresiones regulares
        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]{2,50}$', first_name):
            messages.error(request, '❌ Nombre inválido (solo letras, mínimo 2)')
            return render(request, 'clientes/cliente_form.html')
        
        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]{2,50}$', last_name):
            messages.error(request, '❌ Apellido inválido (solo letras, mínimo 2)')
            return render(request, 'clientes/cliente_form.html')
        
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            messages.error(request, '❌ Email inválido')
            return render(request, 'clientes/cliente_form.html')
        
        if not re.match(r'^[0-9]{10,15}$', phone_number):
            messages.error(request, '❌ Teléfono inválido (10-15 dígitos)')
            return render(request, 'clientes/cliente_form.html')
        
        # Crear cliente
        cliente = Cliente.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            address=address,
            city=city,
            state=state,
            zip_code=zip_code
        )
        messages.success(request, f'✅ Cliente {cliente} creado exitosamente')
        return redirect('clientes:list')
    
    return render(request, 'clientes/cliente_form.html')

@login_required
def cliente_update(request, pk):
    """Editar un cliente existente"""
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        cliente.first_name = request.POST.get('first_name', '').strip()
        cliente.last_name = request.POST.get('last_name', '').strip()
        cliente.email = request.POST.get('email', '').strip()
        cliente.phone_number = request.POST.get('phone_number', '').strip()
        cliente.address = request.POST.get('address', '').strip()
        cliente.city = request.POST.get('city', '').strip()
        cliente.state = request.POST.get('state', '').strip()
        cliente.zip_code = request.POST.get('zip_code', '').strip()
        cliente.save()
        messages.success(request, f'✅ Cliente {cliente} actualizado')
        return redirect('clientes:list')
    
    return render(request, 'clientes/cliente_form.html', {'cliente': cliente})

@login_required
def cliente_delete(request, pk):
    """Eliminar un cliente"""
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, f'✅ Cliente {cliente} eliminado')
        return redirect('clientes:list')
    
    return render(request, 'clientes/cliente_confirm_delete.html', {'cliente': cliente})