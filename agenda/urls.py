from django.urls import path
from . import views

urlpatterns=[
 path('', views.lista_eventos, name='lista_eventos'),
 path('evento/<int:id>/', views.detalhe_evento, name='detalhe_evento'),
 path('criar/', views.criar_evento, name='criar_evento'),
]
