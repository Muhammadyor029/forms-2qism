from django.urls import path
from . import views

urlpatterns = [
    path('', views.royxat, name='royxat'), 
    path('qoshish/', views.qoshish, name='qoshish'),
    path('tahrirlash/<int:pk>/', views.tahrirlash, name='tahrirlash'),
    path('ochirish/<int:pk>/', views.ochirish, name='ochirish'),
]