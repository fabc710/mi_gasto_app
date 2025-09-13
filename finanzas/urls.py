from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('ingreso/', views.agregar_ingreso, name='agregar_ingreso'),
    path('gasto/', views.agregar_gasto, name='agregar_gasto'),
]
