from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('inscripcion/', views.inscripcion, name='inscripcion'),
    path('resumen/', views.resumen, name='resumen'),
    path('herramientas/', views.herramientas, name='herramientas'),
    path('calculadora/', views.calculadora, name='calculadora'),

]
