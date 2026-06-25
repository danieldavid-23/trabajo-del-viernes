from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('', views.cliente_list, name='list'),
    path('nuevo/', views.cliente_create, name='create'),
    path('editar/<int:pk>/', views.cliente_update, name='update'),
    path('eliminar/<int:pk>/', views.cliente_delete, name='delete'),
]