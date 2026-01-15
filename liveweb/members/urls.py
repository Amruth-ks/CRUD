from django.urls import path
from . import views

urlpatterns = [
    path('index', views.index, name='index'),
    path('second', views.second, name='second'),
    path('3D', views.third, name='3rd'),
    path('fun', views.fun, name='final'),
    path('', views.last, name='end'),
    path('add/', views.add, name='add'),
    path('add/addrecord/', views.addrecord, name='addrecord'),
    
    path('delete/<int:id>', views.delete, name='delete'),
    path('update/<int:id>', views.update, name='update'),
    path('update/updaterecord/<int:id>', views.updaterecord, name='updaterecord'),
]
