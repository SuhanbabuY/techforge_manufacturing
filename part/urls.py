from django.urls import path
from part import views



urlpatterns = [
    path('', views.part_list, name='part_list'),
    path('new/', views.part_create, name='part_create'),
    path('edit/<int:pk>', views.part_update, name='part_update'),
    path('delete/<int:pk>', views.part_delete, name='part_delete'),
    
]
