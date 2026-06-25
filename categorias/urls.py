from django.urls import path
from . import views

app_name = 'categorias'

urlpatterns = [
    path('', views.CategoriaListView.as_view(), name='list'),
    path('nuevo/', views.CategoriaCreateView.as_view(), name='create'),
    path('editar/<int:pk>/', views.CategoriaUpdateView.as_view(), name='update'),
    path('eliminar/<int:pk>/', views.CategoriaDeleteView.as_view(), name='delete'),
]
