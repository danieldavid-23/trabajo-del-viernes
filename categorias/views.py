from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import redirect
from .models import Categoria
from .forms import CategoriaForm

class CategoriaListView(LoginRequiredMixin, ListView):
    model = Categoria
    template_name = 'categorias/categoria_list.html'
    context_object_name = 'categorias'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(nombre__icontains=search)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Verificar permisos según rol
        user = self.request.user
        if hasattr(user, 'perfil'):
            context['puede_crear'] = user.perfil.rol in ['ADMIN', 'PRODUCTOR']
            context['puede_editar'] = user.perfil.rol in ['ADMIN', 'PRODUCTOR']
            context['puede_eliminar'] = user.perfil.rol in ['ADMIN']
        else:
            context['puede_crear'] = False
            context['puede_editar'] = False
            context['puede_eliminar'] = False
        return context

class CategoriaCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/categoria_form.html'
    success_url = reverse_lazy('categorias:list')
    
    def test_func(self):
        if self.request.user.is_superuser:
            return True
        if hasattr(self.request.user, 'perfil'):
            return self.request.user.perfil.rol in ['ADMIN', 'PRODUCTOR']
        return False
    
    def handle_no_permission(self):
        messages.error(self.request, '❌ No tienes permisos para crear categorías.')
        return redirect('categorias:list')
    
    def form_valid(self, form):
        messages.success(self.request, f'✅ Categoría "{form.instance.nombre}" creada.')
        return super().form_valid(form)

class CategoriaUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/categoria_form.html'
    success_url = reverse_lazy('categorias:list')
    
    def test_func(self):
        if self.request.user.is_superuser:
            return True
        if hasattr(self.request.user, 'perfil'):
            return self.request.user.perfil.rol in ['ADMIN', 'PRODUCTOR']
        return False
    
    def handle_no_permission(self):
        messages.error(self.request, '❌ No tienes permisos para editar categorías.')
        return redirect('categorias:list')
    
    def form_valid(self, form):
        messages.success(self.request, f'✅ Categoría "{form.instance.nombre}" actualizada.')
        return super().form_valid(form)

class CategoriaDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Categoria
    template_name = 'categorias/categoria_confirm_delete.html'
    success_url = reverse_lazy('categorias:list')
    
    def test_func(self):
        if self.request.user.is_superuser:
            return True
        if hasattr(self.request.user, 'perfil'):
            return self.request.user.perfil.rol == 'ADMIN'
        return False
    
    def handle_no_permission(self):
        messages.error(self.request, '❌ Solo los administradores pueden eliminar categorías.')
        return redirect('categorias:list')
