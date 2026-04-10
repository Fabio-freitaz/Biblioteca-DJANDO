from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_livros, name='lista_livros'),
    path('lido/<int:id>/', views.marcar_lido, name='marcar_lido'),
    path('delete/<int:id>/', views.deletar_livro, name='deletar_livro'),
]
