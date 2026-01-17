from django.urls import path
from worker import views

urlpatterns = [
    path('',views.worker_list, name='worker_list'),
    path('new/', views.worker_create, name='worker_create'),
    path('edit/<int:pk>/', views.worker_update, name='worker_update'),
    path('delete/<int:pk>/', views.worker_delete, name='worker_delete'),
    
    
]
