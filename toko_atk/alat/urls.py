from django.urls import path
from .views import index, tambah, edit, hapus

urlpatterns = [
    path('', index),
    path('tambah/', tambah),
    path('edit/<int:id>/', edit),
    path('hapus/<int:id>/', hapus),
]
