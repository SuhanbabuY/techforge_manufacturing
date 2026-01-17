from django.urls import path
from machine import views

urlpatterns = [
    path('', views.MachineListView.as_view(), name='machine_list'),
    path('new/', views.MachineCreateView.as_view(), name='machine_create'),
    path('<int:pk>/edit/', views.MachineUpdateView.as_view(), name='machine_update'),
    path('<int:pk>/delete/', views.MachineDeleteView.as_view(), name='machine_delete'),
   
    
]
